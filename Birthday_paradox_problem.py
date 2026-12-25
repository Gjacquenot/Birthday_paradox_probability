#!/usr/bin/env python3
#
# Script to generate in English and French, graphs for the
# birthday problem.
#
# **************************************************************
# http://en.wikipedia.org/wiki/Birthday_problem
# From Wikipedia, the free encyclopedia:
# In probability theory, the birthday problem or birthday
# paradox concerns the probability that, in a set of n
# randomly chosen people, some pair of them will have the
# same birthday. By the pigeonhole principle, the probability
# reaches 100% when the number of people reaches 367
# (since there are 366 possible birthdays, including February
# 29). However, 99% probability is reached with just 57 people,
# and 50% probability with 23 people. These conclusions are
# based on the assumption that each day of the year (except
# February 29) is equally probable for a birthday.
#
# The mathematics behind this problem led to a well-known
# cryptographic attack called the birthday attack, which
# uses this probabilistic model to reduce the complexity
# of cracking a hash function.
#
# Text under the
# Creative Commons Attribution-ShareAlike License
# **************************************************************
#
#
# Guillaume Jacquenot
# 2012/12/16
 
import matplotlib.pyplot as plt
import numpy as np


def makePlot(
        generateEnglishPlot=True,
        outputFilename='Birthday_paradox.svg',
        useYLogScale=False):
    N = 91
    n = np.arange(float(N))
    pbar = np.exp(-n * (n - 1) / (2.0 * 365.0))
    p = 1.0 - pbar

    if generateEnglishPlot:
        label_p = 'Probability of a pair'
        label_pbar = 'Probability of no matching pair'
        label_x = 'Number of people'
        label_y = 'Probability'
    else:
        label_p = 'Probabilité de coïncidence'
        label_pbar = 'Probabilité de non-coïncidence'
        label_x = 'Nombre de personnes'
        label_y = 'Probabilité'

    fig, ax = plt.subplots()
    n05 = 0.5 * (1.0 + np.sqrt(1 - 8.0 * 365.0 * np.log(1.0 - 0.5)))
    ax.plot([n05, n05], [0.0, 0.5], c='k', linestyle='--')
    ax.plot([0.0, n05], [0.5, 0.5], c='k', linestyle='--')
    ax.text(23.5, 0.02, ' ~23')
    ax.plot(n, p, c='r', label=label_p)
    ax.plot(n, pbar, c='b', label=label_pbar)

    ax.legend(loc='right')
    ax.set_xlim(0, N)
    if useYLogScale:
        ax.set_ylim(1e-6, 1)
        ax.set_yscale('log')
    else:
        ax.set_ylim(0, 1)
        ax.set_yticks([0.0, 0.2, 0.4, 0.5, 0.6, 0.8, 1.0])
    ax.set_xticks(range(0, N, 10))
    ax.grid(True, ls='-', c='#a0a0a0')
    ax.set_xlabel(label_x)
    ax.set_ylabel(label_y)
    fig.savefig(outputFilename)
    plt.show()
    plt.close(fig)


if __name__ == '__main__':
    makePlot(generateEnglishPlot=True,
             outputFilename='Birthday_paradox.svg')
    makePlot(generateEnglishPlot=False,
             outputFilename='Paradoxe_anniversaire.svg')
