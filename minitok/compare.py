import tiktoken

from minitok.spec import load_spec
from minitok.automata import build_token_dfa, scan

from minitok.bpe_from_scratch import train_bpe, encode, decode

# Your sample text (at least 2 KB: mix of code and normal text)
sample_text = """
def calculate_area(radius):
    if radius < 0:
        return 0
    pi = 3.14159
    return pi * radius * radius

# Some normal text paragraphs below
Tokenization is a fundamental step in language processing and compilers. 
It converts a raw stream of characters into structured tokens like keywords, identifiers, and numbers.
OpenAI's tiktoken uses Byte-Pair Encoding to handle massive vocabularies efficiently.
"""
sample_text += """
def calculate_total(price, quantity):
    total = price * quantity
    return total

def calculate_average(total, count):
    average = total / count
    return average

def check_student(score):
    if score >= 90:
        result = 'Excellent'
    else:
        result = 'Good'
    return result

def update_balance(balance, amount):
    balance = balance + amount
    return balance

def calculate_discount(price, discount):
    result = price - discount
    return result

def compare_values(first, second):
    if first == second:
        result = 'Equal'
    else:
        result = 'Different'
    return result

def process_numbers(number_one, number_two):
    addition = number_one + number_two
    subtraction = number_one - number_two
    multiplication = number_one * number_two
    division = number_one / number_two
    return addition

# Some normal text paragraphs below
The tokenizer reads source code and identifies different
types of tokens. It recognizes identifiers, numbers,
operators, and whitespace. Each token has a type,
a value, and a position in the original source text.

A compiler uses lexical analysis as one of its first
steps. The lexer reads the input from left to right
and groups characters into meaningful tokens. These
tokens are then passed to later stages of compilation.

The reading process must handle different identifiers,
integer values, floating point values, and operators.
For example, student_name, total_price, and item_count
are identifiers. Values such as 100, 250, and 3.14
represent numeric data.

The tokenizer also checks operators such as >=, ==, =,
+, -, *, and /. These operators help describe
calculations and comparisons in a program.

"""

# Load Part A Tokenizer
with open("examples/partb_tokens.json", encoding="utf-8") as f:
    spec = load_spec(f.read())

dfa = build_token_dfa(spec)

# Run Part A
part_a_tokens = scan(dfa, spec, sample_text)

# Run tiktoken
enc = tiktoken.get_encoding("cl100k_base")

print("tiktoken vocabulary size:", enc.n_vocab)

tokens = enc.encode(sample_text)

print("Tiktoken reconstruction successful:", enc.decode(tokens) == sample_text)

# Print results
print("Corpus size:", len(sample_text.encode("utf-8")), "bytes")
print(f"Total tiktoken tokens: {len(tokens)}")
print(f"Total Part A tokens: {len(part_a_tokens)}")

# Run Scratch BPE
merges = train_bpe(sample_text, 100)

print("Scratch BPE vocabulary size:",
      len(set(sample_text)) + len(merges))

bpe_tokens = encode(sample_text, merges)
reconstructed_text = decode(bpe_tokens)

print("Number of BPE merges:", len(merges))
print("Total Scratch BPE tokens:", len(bpe_tokens))
print("First 10 BPE merges:", merges[:10])
print("BPE reconstruction successful:", reconstructed_text == sample_text)

# Tokenization analysis
test_cases = {
    "Rare word": "pneumonoultramicroscopicsilicovolcanoconiosis",
    "Long identifier": "student_reading_progress_tracking_system",
    "Number": "123456789.987654321",
    "Emoji": "😀"
}

print("\n--- Tokenization Analysis ---")

for name, text in test_cases.items():
    print(f"\n{name}: {text}")

    # tiktoken
    tk_ids = enc.encode(text)
    tk_pieces = [enc.decode([token_id]) for token_id in tk_ids]
    print("tiktoken:", tk_pieces)
    print("tiktoken token count:", len(tk_ids))

    # Scratch BPE
    scratch_tokens = encode(text, merges)
    print("Scratch BPE:", scratch_tokens)
    print("Scratch BPE token count:", len(scratch_tokens))

    # Part A
    try:
        part_a_result = scan(dfa, spec, text)
        print("Part A:", [(t.type, t.lexeme) for t in part_a_result])
    except Exception as e:
        print("Part A:", type(e).__name__, str(e))