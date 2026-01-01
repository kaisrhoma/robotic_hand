import numpy as np

def extract_features(window):
    window = np.array(window)

    # RMS
    RMS = np.sqrt(np.mean(window**2))

    # Mean Absolute Value
    MAV = np.mean(np.abs(window))

    # Waveform Length
    WL = np.sum(np.abs(np.diff(window)))

    # Zero Crossings
    ZC = np.sum(np.diff(np.sign(window)) != 0)

    # Slope Sign Changes
    SSC = np.sum(np.diff(np.sign(np.diff(window))) != 0)

    return [RMS, MAV, WL, ZC, SSC]
