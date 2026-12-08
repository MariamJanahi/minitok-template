"""BONUS — Byte-Pair Encoding from scratch (+2% course-total bonus).

Standard library ONLY in this module (tiktoken is for Part B comparisons,
not here). Implement:

  train_bpe(corpus: str, num_merges: int) -> list[tuple[str, str]]
      Learn `num_merges` merge rules from the corpus. Start from the
      character-level vocabulary; repeatedly merge the most frequent
      adjacent pair; record rules in order. Ties: deterministic (e.g.,
      lexicographically smallest pair first).

  encode(text: str, merges: list[tuple[str, str]]) -> list[str]
      Apply merge rules in training order to `text` (start from its
      character sequence) and return the final token list.

  decode(tokens: list[str]) -> str
      Inverse of encode (concatenation).

Autograded by tests/test_bpe_bonus.py. Keep the exact signatures above.
"""

from __future__ import annotations


def train_bpe(corpus: str, num_merges: int) -> list[tuple[str, str]]:
    # TODO(BONUS): implement
   # start with every character as its own token
    tokens = list(corpus)
    merges = []

    if num_merges <= 0 or len(tokens) < 2:
        return merges

    for step in range(num_merges):
        # 1. count how often each pair of neighbors shows up
        counts = {}
        for i in range(len(tokens) - 1):
            pair = (tokens[i], tokens[i + 1])
            if pair in counts:
                counts[pair] += 1
            else:
                counts[pair] = 1

        # no pairs left, so nothing more to merge
        if len(counts) == 0:
            break

        # 2. find the best pair: highest count,
        #    and if there is a tie, the smallest pair alphabetically
        best_pair = None
        best_count = -1
        for pair in counts:
            c = counts[pair]
            if best_pair is None or c > best_count or (c == best_count and pair < best_pair):
                best_pair = pair
                best_count = c

        # 3. remember this rule
        merges.append(best_pair)

        # 4. rebuild the token list with the pair merged
        tokens = apply_merge(tokens, best_pair)

    return merges


def apply_merge(tokens: list[str], pair: tuple[str, str]) -> list[str]:
    # helper: merge every occurrence of `pair`, left to right
    new_tokens = []
    i = 0
    while i < len(tokens):
        if i < len(tokens) - 1 and tokens[i] == pair[0] and tokens[i + 1] == pair[1]:
            new_tokens.append(pair[0] + pair[1])
            i += 2  # skip both tokens we just merged
        else:
            new_tokens.append(tokens[i])
            i += 1
    return new_tokens

def encode(text: str, merges: list[tuple[str, str]]) -> list[str]:
    # TODO(BONUS): implement
   # start from characters, then apply each rule in the order it was learned
    tokens = list(text)
    for pair in merges:
        tokens = apply_merge(tokens, pair)
    return tokens

def decode(tokens: list[str]) -> str:
    # TODO(BONUS): implement
   # just glue the tokens back together
    return "".join(tokens)