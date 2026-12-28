"""Fonctions de statistique descriptive."""


def moyenne(x):
    return round(sum(x) / len(x), 2)  # moyenne arithmétique


def mediane(x):
    x = sorted(x)
    n = len(x)
    if n % 2 == 1:
        return x[n // 2]
    return (x[n // 2 - 1] + x[n // 2]) / 2


def variance(x):
    m = moyenne(x)
    return sum((v - m) ** 2 for v in x) / len(x)


def ecart_type(x):
    return variance(x) ** 0.5
