from parser import Parser
from token_lexic import Token


class Main:
    def __init__(self) -> None:
        tokens: list[Token] = [
            Token("reservada_if", "if"),
            Token("id", "soma"),
            Token("operador_condicional", ">"),
            Token("num", "5"),
            Token("reservada_then", "then"),
            Token("id", "soma"),
            Token("operador_atribuicao", "="),
            Token("num", "3"),
            Token("reservada_else", "else"),
            Token("id", "soma"),
            Token("operador_atribuicao", "="),
            Token("num", "2"),
            Token("EOF", "$"),
        ]
        parser: Parser = Parser(tokens)
        parser.main()


if __name__ == "__main__":
    Main()
