
from switchscript import Lexer

with open("test.sw", "r", encoding="utf-8") as file:
    source = file.read()

lexer = Lexer(source)
tokens = lexer.tokenize()

print("=== SWITCHSCRIPT LEXER ===")

for token in tokens:
    print(token)

print(f"\nTokens generated: {len(tokens)}")
