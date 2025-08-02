You are expert in Analysising the Problem Statement. Give problem statement, Analysis and define the possible scenaios need to address and Update it in README.md

PROBLEM STATEMENT: Given input audio from the Playstation Controller, Need to figure out Who is closest to the controller.

ANALYSIS:
- **Audio Input Source**: PlayStation controller microphone captures audio from surrounding environment
- **Distance Estimation Challenge**: Audio signal strength typically decreases with distance but varies with speaker volume and orientation
- **Signal Processing Requirements**: 
  - Real-time audio processing capabilities
  - Noise filtering and background sound suppression
  - Voice activity detection to isolate speech segments
- **Hardware Limitations**: Single microphone limits directional analysis compared to microphone arrays
- **Environmental Factors**: Room acoustics, echo, reverberation, and ambient noise affect accuracy
- **Multi-Speaker Identification**: Need to distinguish between different speakers in the same environment
- **Gaming Context**: Solution must work in real-time for interactive gaming scenarios

POSSIBLE SCENARIOS TO ADDRESS:
1. **Single Speaker at Variable Distance**: One person speaking while moving closer/farther from controller
2. **Multiple Simultaneous Speakers**: Several people talking at different distances simultaneously
3. **Noisy Gaming Environment**: Background game audio, music, or environmental sounds
4. **Quiet vs Loud Speech**: Different speaking volumes affecting distance perception accuracy
5. **Speaker Orientation Changes**: Person turning away or facing different directions while speaking
6. **Controller Movement**: Player moving controller during gameplay affecting audio capture
7. **Echo and Reverberation**: Large rooms or hard surfaces causing audio reflections
8. **Overlapping Speech**: Multiple people speaking at the same time
9. **Silent Periods**: No speech detected requiring system fallback behavior
10. **Voice Recognition Integration**: Identifying specific users along with proximity detection

### KEY AUDIO ATTRIBUTES FOR CLOSEST SPEAKER DETECTION:
1. **Signal Strength (Amplitude)**: Higher amplitude generally indicates proximity to the microphone.
2. **Signal-to-Noise Ratio (SNR)**: A higher SNR suggests the speaker is closer, as their voice dominates over background noise.
3. **Frequency Response**: Proximity affects the frequency spectrum, with closer speakers producing more low-frequency energy.
4. **Onset Time**: The time it takes for the sound to reach the microphone can indicate distance.
5. **Energy Decay Rate**: Faster decay rates in energy levels suggest closer proximity.
6. **Echo and Reverberation Levels**: Lower levels of echo and reverberation typically indicate a closer speaker.
7. **Voice Clarity**: Clearer speech signals are often associated with closer speakers.
8. **Dynamic Range**: Variations in loudness can help differentiate between speakers at different distances.