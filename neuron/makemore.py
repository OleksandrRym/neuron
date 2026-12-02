import torch

if __name__ == '__main__':
    words = open('names.txt', 'r').read().splitlines()
    print(words[:10])
    b = {}
    for w in words:
        chs = ['<S>'] + list(w) + ['</E>']
        for ch1, ch2 in zip(chs, chs[1:]):
            bigram = (ch1, ch2)
            b[bigram] = b.get(bigram, 0) + 1
print(sorted(b.items(), key=lambda x: x[1], reverse=True))
