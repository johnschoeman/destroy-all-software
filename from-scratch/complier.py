#!/usr/bin/env python3

import re

code = open("./sample.src").read()

# lexer (tokenizer) -> parser -> code generator


# def f() 1 end
# ->
# def
# f
# (
# )
# 1
# end
class Tokenizer:
    TOKEN_TYPES = [
        ["def", "\\bdef\\b"],
        ["end", "\\bend\\b"],
        ["identifier", "\\b[a-z]+\\b"],
        ["integer", "\\b[0-9]+\\b"],
        ["oparen", "\\("],
        ["cparen", "\\)"],
        ["comma", ","],
    ]

    def __init__(self, code):
        self.code = code

    def tokenize(self):
        tokens = []
        while self.code:
            [token, nextCode] = self.take_token(self.code)
            if token:
                tokens.append(token)
                self.code = nextCode
            else:
                raise Exception(f"Couldn't match token on {self.code}")
        return tokens

    def take_token(self, code):
        for [token_type, token_re] in self.TOKEN_TYPES:
            regex = rf"\A({token_re})"
            match = re.search(regex, self.code)
            if match:
                token = match.group(0)
                nextCode = re.sub(regex, "", self.code, 1).lstrip()
                return [Token(token_type, token), nextCode]
        return [None, code]


class Token:
    def __init__(self, type, value):
      self.type = type
      self.value = value

    def __repr__(self):
        return f"{self.type}: {self.value}"

# DEF
#   NAME: "f"
#   ARGS: ["x", "y", "z"]
#   BODY:
#      INTEGER_LITERAL: 1

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens

    def parse(self):
        return self.parse_def()

    def parse_def(self):
        self.consume("def")
        name = self.consume("identifier").value
        arg_names = self.parse_arg_names()
        body = self.parse_expr()
        self.consume("end")
        return DefNode(name, arg_names, body)

    def parse_arg_names(self):
        arg_names = []
        self.consume("oparen")
        if self.peek("identifier"):
            arg_names.append(self.consume("identifier").value)
            while self.peek("comma"):
                self.consume("comma")
                arg_names.append(self.consume("identifier").value)
        self.consume("cparen")
        return arg_names

    def parse_expr(self):
        if self.peek("integer"):
            return self.parse_integer()
        elif self.peek("identifier") & self.peek("oparen", 1):
            return self.parse_call()
        else:
            return self.parse_var_reference()

    def parse_integer(self):
        value = self.consume("integer").value
        return IntegerNode(value)

    def parse_call(self):
        f_name = self.consume("identifier").value
        args_exprs = self.parse_arg_exprs()
        return CallNode(f_name, args_exprs)

    def parse_arg_exprs(self):
        arg_names = []
        self.consume("oparen")
        if not self.peek("cparen"):
            arg_names.append(self.parse_expr())
            while self.peek("comma"):
                self.consume("comma")
                arg_names.append(self.parse_expr())
        self.consume("cparen")
        return arg_names

    def parse_var_reference(self):
        return VarRefNode(self.consume("identifier").value)

    def peek(self, expected_type, look_ahead = 0):
        token = self.tokens[look_ahead]
        return token.type == expected_type

    def consume(self, expected_type):
        token = self.tokens[0]
        self.tokens = self.tokens[1:]
        if token.type == expected_type:
            return token
        else:
            raise Exception(f"Got {token.type} with value {token.value} expected {expected_type}")

class DefNode:
    def __init__(self, name, arg_names, body):
        self.name = name
        self.arg_names = arg_names
        self.body = body

    def __repr__(self):
        return f"DefNode: name: {self.name} arg_names: {self.arg_names} body: [ {self.body} ]"

class IntegerNode:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"IntegerNode value: {self.value}"

class CallNode:
    def __init__(self, name, arg_exprs):
        self.name = name
        self.arg_exprs = arg_exprs

    def __repr__(self):
        return f"CallNode name: {self.name} arg_exprs: {self.arg_exprs}"

class VarRefNode:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"VarRefNode value: {self.value}"


class CodeGenerator:
    def generate(self, node):
        match node:
            case DefNode():
                return "function %s(%s) { return %s };" %(
                        node.name,
                        ",".join(node.arg_names),
                        self.generate(node.body)
                        )
            case CallNode():
                return "%s(%s)" %(
                        node.name,
                        ",".join(map(lambda n: self.generate(n), node.arg_exprs))
                        )
            case VarRefNode():
                return node.value
            case IntegerNode():
                return node.value
            case _:
                raise Exception(f"Unexpected node: {node}")

tokenizer = Tokenizer(code)
tokens = tokenizer.tokenize()
# print("\n".join(list(map(lambda x: repr(x), tokens))))

tree = Parser(tokens).parse()

# print(tree)

generated = CodeGenerator().generate(tree)

RUNTIME = "function add(x,y) { return x + y };"
TEST = "console.log(f(1,2));"

print("\n".join([RUNTIME, generated, TEST]))
