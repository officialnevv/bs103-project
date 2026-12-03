import numpy as np


def to_grayscale(rgb):
    weights = np.array([0.299, 0.587, 0.114])
    gray = rgb @ weights
    return np.round(gray).astype(np.uint8)


def adjust_brightness(rgb, beta):
    result = rgb.astype(np.int32) + beta
    return np.clip(result, 0, 255).astype(np.uint8)


def flip_horizontal(rgb):
    width = rgb.shape[1]
    J = np.eye(width)[::-1]
    channels = [rgb[:, :, c] @ J for c in range(3)]
    return np.stack(channels, axis=2).astype(np.uint8)


def to_black_white(rgb, threshold=128):
    gray = to_grayscale(rgb)
    binary = np.where(gray >= threshold, 255, 0)
    return binary.astype(np.uint8)
