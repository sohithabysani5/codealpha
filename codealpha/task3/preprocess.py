from music21 import converter, note, chord
import glob
import numpy as np
import pickle

notes = []

for file in glob.glob("dataset/*.mid"):
    print("Reading:", file)

    try:
        midi = converter.parse(file)
    except:
        print("Skipping bad file:", file)
        continue

    notes_to_parse = midi.flatten().notes

    for element in notes_to_parse:

        if isinstance(element, note.Note):
            notes.append(str(element.pitch))

        elif isinstance(element, chord.Chord):
            notes.append('.'.join(str(n) for n in element.normalOrder))

print("Total Notes:", len(notes))

sequence_length = 100

pitchnames = sorted(set(notes))
note_to_int = dict(
    (note, number)
    for number, note in enumerate(pitchnames)
)

network_input = []
network_output = []

for i in range(len(notes) - sequence_length):
    sequence_in = notes[i:i + sequence_length]
    sequence_out = notes[i + sequence_length]

    network_input.append(
        [note_to_int[n] for n in sequence_in]
    )

    network_output.append(
        note_to_int[sequence_out]
    )

n_patterns = len(network_input)

if n_patterns == 0:
    print("No patterns found. Add more MIDI files.")
    exit()

network_input = np.reshape(
    network_input,
    (n_patterns, sequence_length, 1)
)

network_input = network_input / float(len(pitchnames))

pickle.dump(network_input, open('network_input.pkl', 'wb'))
pickle.dump(network_output, open('network_output.pkl', 'wb'))
pickle.dump(pitchnames, open('pitchnames.pkl', 'wb'))

print("Patterns:", n_patterns)
print("Saved preprocessing files")