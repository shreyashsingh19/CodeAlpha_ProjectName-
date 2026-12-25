import glob
import torch
import torch.nn as nn

from music21 import converter, instrument, note, chord, stream


def load_midi_files(folder_path):
    notes = []

    midi_files = (
        glob.glob(folder_path + "/*.mid") +
        glob.glob(folder_path + "/*.midi")
    )

    for file_path in midi_files:
        print("Reading:", file_path)

        midi = converter.parse(file_path)

        parts = instrument.partitionByInstrument(midi)

        if parts:
            music_notes = parts.parts[0].recurse()
        else:
            music_notes = midi.flat.notes

        for item in music_notes:
            if isinstance(item, note.Note):
                notes.append(str(item.pitch))

            elif isinstance(item, chord.Chord):
                chord_value = ".".join(
                    str(number)
                    for number in item.normalOrder
                )
                notes.append(chord_value)

    return notes


notes = load_midi_files("midi_dataset")

if len(notes) < 30:
    print("Not enough notes. Add more MIDI files.")
    exit()

print("Total notes found:", len(notes))


unique_notes = sorted(set(notes))

note_to_number = {
    item: number
    for number, item in enumerate(unique_notes)
}

number_to_note = {
    number: item
    for item, number in note_to_number.items()
}


sequence_length = 20

X = []
y = []

for index in range(len(notes) - sequence_length):
    input_sequence = notes[index:index + sequence_length]
    output_note = notes[index + sequence_length]

    X.append([
        note_to_number[item]
        for item in input_sequence
    ])

    y.append(note_to_number[output_note])


X = torch.tensor(X, dtype=torch.long)
y = torch.tensor(y, dtype=torch.long)


class MusicLSTM(nn.Module):

    def __init__(self, number_of_notes):
        super().__init__()

        self.embedding = nn.Embedding(
            number_of_notes,
            128
        )

        self.lstm = nn.LSTM(
            input_size=128,
            hidden_size=256,
            num_layers=2,
            batch_first=True
        )

        self.output_layer = nn.Linear(
            256,
            number_of_notes
        )

    def forward(self, x):
        x = self.embedding(x)

        output, _ = self.lstm(x)

        last_output = output[:, -1, :]

        return self.output_layer(last_output)


model = MusicLSTM(len(unique_notes))

loss_function = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)


number_of_epochs = 50

for epoch in range(number_of_epochs):
    optimizer.zero_grad()

    prediction = model(X)

    loss = loss_function(prediction, y)

    loss.backward()
    optimizer.step()

    print(
        f"Epoch {epoch + 1}/{number_of_epochs}, "
        f"Loss: {loss.item():.4f}"
    )


def generate_music(seed_notes, number_of_new_notes=100):
    model.eval()

    generated_notes = seed_notes.copy()

    with torch.no_grad():
        for _ in range(number_of_new_notes):
            last_notes = generated_notes[-sequence_length:]

            input_data = torch.tensor(
                [[note_to_number[item] for item in last_notes]],
                dtype=torch.long
            )

            prediction = model(input_data)

            probabilities = torch.softmax(
                prediction,
                dim=1
            )

            next_number = torch.multinomial(
                probabilities,
                num_samples=1
            ).item()

            next_note = number_to_note[next_number]

            generated_notes.append(next_note)

    return generated_notes


seed_notes = notes[:sequence_length]

generated_notes = generate_music(seed_notes)


output_stream = stream.Stream()

for item in generated_notes:
    try:
        if "." in item:
            chord_numbers = item.split(".")

            new_chord = chord.Chord(
                [int(number) for number in chord_numbers]
            )

            output_stream.append(new_chord)
        else:
            output_stream.append(note.Note(item))

    except Exception:
        print("Skipped invalid note:", item)
        continue


output_stream.write(
    "midi",
    fp="generated_music.mid"
)

print("Music generation completed!")
print("Output file: generated_music.mid")