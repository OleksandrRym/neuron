import torch

if __name__ == '__main__':
    words = open('names.txt', 'r').read().splitlines()
    print(words[:10])
    N = torch.zeros((28, 28), dtype=torch.int32)
    chars = sorted(list(set(''.join(words))))
    stoi = {s:i for i, s in enumerate(chars)}
    for w in words:
        chs = ['<S>'] + list(w) + ['</E>']
        for ch1, ch2 in zip(chs, chs[1:]):
            bigram = (ch1, ch2)
            b[bigram] = b.get(bigram, 0) + 1
print(a)