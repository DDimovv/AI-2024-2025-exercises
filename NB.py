import os
import csv
from sklearn.naive_bayes import CategoricalNB
from sklearn.naive_bayes import GaussianNB
from sklearn.preprocessing import OrdinalEncoder

os.environ['OPEclassifierLAS_NUM_THREADS'] = '1'
from submission_script import *
from dataset_script import dataset

# Ova e primerok od podatochnoto mnozestvo, za treniranje/evaluacija koristete ja
# importiranata promenliva dataset
dataset_sample = [['C', 'S', 'O', '1', '2', '1', '1', '2', '1', '2', '0'],
                  ['D', 'S', 'O', '1', '3', '1', '1', '2', '1', '2', '0'],
                  ['C', 'S', 'O', '1', '3', '1', '1', '2', '1', '1', '0'],
                  ['D', 'S', 'O', '1', '3', '1', '1', '2', '1', '2', '0'],
                  ['D', 'A', 'O', '1', '3', '1', '1', '2', '1', '2', '0']]


if __name__ == '__main__':
    # Vashiot kod tuka
    data = dataset
    encoder=OrdinalEncoder()
    encoder.fit([row[:-1] for row in data])

    train_set = data[:int(0.75 * len(data))]
    train_X = [row[:-1] for row in train_set]
    train_Y = [row[-1] for row in train_set]

    test_set = data[int(0.75 * len(data)):]
    test_X = [row[:-1] for row in test_set]
    test_Y = [row[-1] for row in test_set]

    classifier=CategoricalNB()

    train_X_enc = encoder.transform(train_X)
    test_X_enc = encoder.transform(test_X)

    classifier.fit(train_X_enc, train_Y)

    accuracy =0
    for sample_X, gt_class in zip(test_X_enc, test_Y):
        predicted_class = classifier.predict([sample_X])[0]
        if predicted_class == gt_class:
            accuracy += 1

    accuracy = accuracy/len(test_X_enc)
    print(accuracy)
    new_data = input().split(" ")
    new_data_enc = encoder.transform([new_data])

    predicted_class = classifier.predict(new_data_enc)[0]
    probs = classifier.predict_proba(new_data_enc)[0]

    print(predicted_class)
    print(probs)

    submit_train_data(train_X, train_Y)
    submit_test_data(test_X, test_Y)
    submit_classifier(classifier)
    submit_encoder(encoder)
