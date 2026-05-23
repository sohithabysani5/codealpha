import pickle
import numpy as np

from tensorflow.keras.models import load_model
from music21 import instrument, note, stream, chord

network_input = pickle.load(open('network_input.pkl', 'rb'))
pitchnames = pickle.load(open('pitchnames.pkl', 'rb'))

n_vocab = len(pitchnames)

model = load_model('music_model.h5')

int_to_note = dict(
    (number, note)
    for number, note in enumerate(pitchnames)
)

start = np.random.randint(0, len(network_input)-1)

pattern = network_input[start]
prediction_output = []

for note_index in range(200):

    prediction_input = np.reshape(
        pattern,
        (1, len(pattern), 1)
    )

    prediction_input = prediction_input / float(n_vocab)

    prediction = model.predict(
        prediction_input,
        verbose=0
    )

    index = np.argmax(prediction)

    result = int_to_note[index]
    prediction_output.append(result)

    pattern = np.append(pattern, index)
    pattern = pattern[1:]

offset = 0
output_notes = []

for pattern in prediction_output:

    if ('.' in pattern) or pattern.isdigit():

        notes_in_chord = pattern.split('.')
        notes = []

        for current_note in notes_in_chord:
            new_note = note.Note(int(current_note))
            new_note.storedInstrument = instrument.Piano()
            notes.append(new_note)

        new_chord = chord.Chord(notes)
        new_chord.offset = offset
        output_notes.append(new_chord)

    else:

        new_note = note.Note(pattern)
        new_note.offset = offset
        new_note.storedInstrument = instrument.Piano()
        output_notes.append(new_note)

    offset += 0.5

midi_stream = stream.Stream(output_notes)

midi_stream.write(
    'midi',
    fp='output.mid'
)

print("Music Generated")
print("Saved as output.mid")