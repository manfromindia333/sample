import numpy as np
import scipy.signal as signal

class AudioProcessor:
    def __init__(self):
        """
        Initialize the AudioProcessor with default parameters for noise filtering,
        voice activity detection, and audio analysis.
        """
        self.noise_threshold = 0.01  # Threshold for detecting voice activity
        self.sample_rate = 16000  # Sampling rate in Hz

    def filter_noise(self, audio_data):
        """
        Apply noise filtering to the audio data using a median filter.
        This helps reduce random noise in the signal.
        """
        filtered_audio = signal.medfilt(audio_data, kernel_size=3)
        return filtered_audio

    def detect_voice_activity(self, audio_data):
        """
        Detect whether voice activity is present in the audio data.
        This is done by calculating the energy of the signal and comparing it
        to a predefined noise threshold.
        """
        energy = np.sum(audio_data**2) / len(audio_data)
        return energy > self.noise_threshold

    def estimate_distance(self, audio_data):
        """
        Estimate the distance of the speaker from the microphone based on
        the signal strength (amplitude). A simplified inverse relationship
        is used for demonstration purposes.
        """
        signal_strength = np.max(np.abs(audio_data))
        distance = 1 / (signal_strength + 1e-6)  # Avoid division by zero
        return distance

    def process_audio(self, audio_data):
        """
        Process the audio data to filter noise, detect voice activity, and
        estimate the distance of the speaker if voice is detected.
        """
        filtered_audio = self.filter_noise(audio_data)
        if self.detect_voice_activity(filtered_audio):
            distance = self.estimate_distance(filtered_audio)
            return {"voice_detected": True, "distance": distance}
        else:
            return {"voice_detected": False, "distance": None}

    def compute_signal_strength(self, audio_data):
        """
        Compute the signal strength (amplitude) of the audio data.
        This is a key attribute for determining proximity.
        """
        return np.max(np.abs(audio_data))

    def compute_snr(self, audio_data, noise_data):
        """
        Compute the Signal-to-Noise Ratio (SNR) to measure the clarity of the
        audio signal relative to background noise.
        """
        signal_power = np.mean(audio_data**2)
        noise_power = np.mean(noise_data**2)
        return 10 * np.log10(signal_power / (noise_power + 1e-6))

    def compute_frequency_response(self, audio_data):
        """
        Analyze the frequency response of the audio data using the Welch method.
        This helps identify how proximity affects the frequency spectrum.
        """
        freqs, power_spectrum = signal.welch(audio_data, fs=self.sample_rate)
        return freqs, power_spectrum

    def compute_onset_time(self, audio_data):
        """
        Estimate the onset time of the audio signal by analyzing the cumulative
        energy and identifying when it crosses a threshold.
        """
        energy = np.cumsum(audio_data**2)
        threshold = 0.1 * np.max(energy)
        onset_index = np.argmax(energy > threshold)
        return onset_index / self.sample_rate

    def compute_echo_reverberation(self, audio_data):
        """
        Estimate the levels of echo and reverberation in the audio signal by
        calculating the autocorrelation of the signal.
        """
        autocorr = np.correlate(audio_data, audio_data, mode='full')
        return np.sum(autocorr[len(autocorr)//2:])

    def compute_dynamic_range(self, audio_data):
        """
        Compute the dynamic range of the audio signal, which is the difference
        between the maximum and minimum amplitude values.
        """
        return np.max(audio_data) - np.min(audio_data)

    def extract_key_attributes(self, audio_data, noise_data):
        """
        Extract key attributes from the audio data for closest speaker detection.
        These attributes include signal strength, SNR, frequency response,
        onset time, echo/reverberation levels, and dynamic range.
        """
        attributes = {
            "signal_strength": self.compute_signal_strength(audio_data),
            "snr": self.compute_snr(audio_data, noise_data),
            "frequency_response": self.compute_frequency_response(audio_data),
            "onset_time": self.compute_onset_time(audio_data),
            "echo_reverberation": self.compute_echo_reverberation(audio_data),
            "dynamic_range": self.compute_dynamic_range(audio_data),
        }
        return attributes

    def calculate_proximity(self, attributes):
        """
        Calculate a proximity value based on the computed key attributes.
        Higher proximity values indicate closer speakers.
        :param attributes: Dictionary of key attributes
        :return: Proximity value
        """
        # Assign weights to each attribute (these can be tuned based on experimentation)
        weights = {
            "signal_strength": 0.4,
            "snr": 0.3,
            "frequency_response": 0.1,  # Placeholder, not directly used in this example
            "onset_time": -0.2,  # Negative weight as longer onset times indicate farther speakers
            "echo_reverberation": -0.1,  # Negative weight as higher echo indicates farther speakers
            "dynamic_range": 0.2
        }

        # Calculate proximity as a weighted sum of attributes
        proximity = (
            weights["signal_strength"] * attributes["signal_strength"] +
            weights["snr"] * attributes["snr"] +
            weights["onset_time"] * attributes["onset_time"] +
            weights["echo_reverberation"] * attributes["echo_reverberation"] +
            weights["dynamic_range"] * attributes["dynamic_range"]
        )

        return proximity

# Example usage
if __name__ == "__main__":
    # Simulated audio and noise data (replace with real audio input)
    simulated_audio = np.random.randn(16000) * 0.01  # 1 second of noise
    simulated_noise = np.random.randn(16000) * 0.005
    processor = AudioProcessor()
    attributes = processor.extract_key_attributes(simulated_audio, simulated_noise)
    proximity = processor.calculate_proximity(attributes)
    print(f"Proximity Value: {proximity}")
