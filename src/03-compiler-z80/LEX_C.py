# Team 1 - Subject: Compilers
# Members:
# 1. Cano Nieto Carlos Arturo
# 2. Cortes Bolaños Luis Angel
# 3. Martinez Garcia Luis Angel
# 4. Rodriguez Jaramillo Alejandro
# 5. Urbano Meza Joseph Gael

import ply.lex as lex

erroresLEX = []

# ===============================
# TOKENS
# ===============================
tokens = (
    # Tipos de datos y palabras clave
    'INT', 'FLOAT', 'CHAR', 'DOUBLE', 'LONG', 'SHORT',
    'RETURN', 'IF', 'ELSE', 'PRINTF',

    # Identificadores y literales
    'ID', 'NUMBER', 'STRING',

    # Operadores
    'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
    'GT', 'LT', 'EQUALS', 'IGUALS',

    # Símbolos
    'LPAREN', 'RPAREN', 'LBRACE', 'RBRACE',
    'SEMICOLON', 'COMMA'
)

# ===============================
# REGLAS DE EXPRESIONES REGULARES
# ===============================

# Palabras reservadas
def t_INT(t):
    r'int'
    return t

def t_FLOAT(t):
    r'float'
    return t

def t_CHAR(t):
    r'char'
    return t

def t_DOUBLE(t):
    r'double'
    return t

def t_LONG(t):
    r'long'
    return t

def t_SHORT(t):
    r'short'
    return t

def t_RETURN(t):
    r'return'
    return t

def t_IF(t):
    r'if'
    return t

def t_ELSE(t):
    r'else'
    return t

def t_PRINTF(t):
    r'printf'
    return t

# Operadores
t_PLUS    = r'\+'
t_MINUS   = r'-'
t_TIMES   = r'\*'
t_DIVIDE  = r'/'
t_EQUALS  = r'=='
t_IGUALS  = r'='
t_GT      = r'>'
t_LT      = r'<'

# Símbolos
t_LPAREN  = r'\('
t_RPAREN  = r'\)'
t_LBRACE  = r'\{'
t_RBRACE  = r'\}'
t_SEMICOLON = r';'
t_COMMA   = r','

# Literales
def t_STRING(t):
    r'"[^"\n]*"'
    t.value = t.value[1:-1]  # quitar comillas
    return t

def t_NUMBER(t):
    r'\d+'
    t.value = int(t.value)
    return t

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z0-9_]*'
    # Evita conflicto con palabras clave
    reserved = {
        'int': 'INT', 'float': 'FLOAT', 'char': 'CHAR',
        'double': 'DOUBLE', 'long': 'LONG', 'short': 'SHORT',
        'return': 'RETURN', 'if': 'IF', 'else': 'ELSE', 'printf': 'PRINTF'
    }
    t.type = reserved.get(t.value, 'ID')
    return t

# Ignorar espacios y tabulaciones
t_ignore = ' \t'

# Nueva línea
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

# Ignorar headers
def t_HEADER(t):
    r'\#include\s*(<[^>]+>|"[^"]+")'
    pass

# Manejo de errores léxicos
def t_error(t):
    erroresLEX.append(f"Carácter ilegal '{t.value[0]}' en posición {t.lexpos}")
    t.lexer.skip(1)

# Construcción del analizador léxico
lexer = lex.lex()

# ===============================
# FUNCIONES AUXILIARES
# ===============================
def analyze_code(code):
    """Analiza código y retorna lista de tokens"""
    lexer.input(code)
    tokens_list = []
    for tok in lexer:
        tokens_list.append({
            'type': tok.type,
            'value': tok.value,
            'lineno': tok.lineno,
            'lexpos': tok.lexpos
        })
    return tokens_list

def get_lexical_errors():
    """Retorna los errores léxicos acumulados"""
    return erroresLEX.copy()
