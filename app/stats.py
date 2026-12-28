"""Fonctions de statistique descriptive."""


def moyenne(x):
    return sum(x) / len(x)


def mediane(x):
    x = sorted(x)
    n = len(x)
    if n % 2 == 1:
        return x[n // 2]
    return (x[n // 2 - 1] + x[n // 2]) / 2
