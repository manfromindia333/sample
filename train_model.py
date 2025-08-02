import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from audio_processing import AudioProcessor

def prepare_dataset(audio_files, noise_files, labels):
    """
    Prepare the dataset by extracting key attributes from audio files.
    :param audio_files: List of audio file data (numpy arrays)
    :param noise_files: List of noise file data (numpy arrays)
    :param labels: List of labels corresponding to the audio files
    :return: DataFrame containing features and labels
    """
    processor = AudioProcessor()
    features = []
    for audio, noise in zip(audio_files, noise_files):
        attributes = processor.extract_key_attributes(audio, noise)
        features.append(attributes)
    return pd.DataFrame(features), labels

def train_model(features, labels):
    """
    Train a machine learning model to classify the closest speaker.
    :param features: DataFrame containing the extracted features
    :param labels: List of labels corresponding to the features
    :return: Trained model
    """
    # Split the data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(features, labels, test_size=0.2, random_state=42)

    # Train a Random Forest Classifier
    model = RandomForestClassifier(random_state=42)
    model.fit(X_train, y_train)

    # Evaluate the model
    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred))

    return model

if __name__ == "__main__":
    # Simulated dataset (replace with actual audio and noise data)
    simulated_audio_files = [np.random.randn(16000) * 0.01 for _ in range(100)]
    simulated_noise_files = [np.random.randn(16000) * 0.005 for _ in range(100)]
    simulated_labels = np.random.choice(["closest", "second_closest", "far"], size=100)

    # Prepare the dataset
    features, labels = prepare_dataset(simulated_audio_files, simulated_noise_files, simulated_labels)

    # Train the model
    model = train_model(features, labels)
