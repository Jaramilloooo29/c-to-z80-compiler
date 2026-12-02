# C-to-Z80 Compiler — Compilador Modular en Python

Compilador didáctico para un subconjunto del lenguaje **C**, desarrollado en **Python** con **PLY (Lex/Yacc)**, interfaz gráfica en **ttkbootstrap**, visualización de Árboles de Sintaxis Abstracta (**Graphviz**) y generación de código ensamblador **Zilog Z80** y código objeto hexadecimal.

> **UNAM · Facultad de Ingeniería** — Compilers (0434), Grupo 5 · Equipo 1 · Semestre 2026-1  
> *Profesor: Ing. René Adrián Dávila Pérez*

---

## Arquitectura del proyecto

El repositorio unifica las tres fases evolutivas del compilador en módulos independientes y ejecutables:

| Etapa | Carpeta | Alcance técnico |
| :--- | :--- | :--- |
| **1. Analizador Léxico** | [`src/01-lexer`](src/01-lexer) | Tokenización con `ply.lex` (palabras clave, identificadores, operadores, constantes, puntuación y literales), reporte de errores léxicos y GUI con selector de temas. |
| **2. Parser + SDT** | [`src/02-parser-sdt`](src/02-parser-sdt) | Análisis sintáctico LALR (`ply.yacc`), análisis semántico dirigido por sintaxis con tabla de símbolos (`SymbolTable` y validación de variables) y renderizado de AST. |
| **3. Compilador Completo** | [`src/03-compiler-z80`](src/03-compiler-z80) | Pipeline completo: Lexer → Parser/AST (Graphviz) → Ensamblador Zilog Z80 (`codigo.asm`) → Código objeto hexadecimal (`codigo.hex`). |

---

## Ejemplo de salida generada

### Árbol de Sintaxis Abstracta (AST)

![Ejemplo de árbol sintáctico generado](media/ast-example.png)

### Salidas de compilación (Etapa 3)
* **Ensamblador Z80:** [`examples/sample-outputs/codigo.asm`](examples/sample-outputs/codigo.asm)
* **Código objeto hexadecimal:** [`examples/sample-outputs/codigo.hex`](examples/sample-outputs/codigo.hex)

---

## Requisitos e instalación

1. **Python 3.10+** (con `tkinter` incluido).
2. **Graphviz** instalado en el sistema y agregado al `PATH` (necesario para exportar el AST a imagen en las etapas 2 y 3).
3. Instalar dependencias de Python:

```bash
python -m venv .venv
source .venv/Scripts/activate   # En Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

---

## Ejecución

Cada módulo se ejecuta desde su propia carpeta para resolver correctamente sus importaciones y recursos locales:

```bash
# Etapa 1 — Analizador Léxico
cd src/01-lexer && python GUI.py

# Etapa 2 — Parser y Análisis Semántico (SDT)
cd src/02-parser-sdt && python GUI.py

# Etapa 3 — Compilador Completo (AST + Z80 ASM + HEX)
cd src/03-compiler-z80 && python GUI.py
```

Desde la interfaz gráfica puedes cargar cualquiera de los archivos de prueba ubicados en [`examples/`](examples/).

---

## Documentación técnica

Los reportes académicos de cada etapa están indexados en [`docs/README.md`](docs/README.md):

1. [`docs/01-practice-compilers-overview.pdf`](docs/01-practice-compilers-overview.pdf) — Panorama de compiladores y ensambladores.
2. [`docs/02-lexical-analyzer-report.pdf`](docs/02-lexical-analyzer-report.pdf) — Diseño e implementación del analizador léxico.
3. [`docs/03-parser-sdt-report.pdf`](docs/03-parser-sdt-report.pdf) — Analizador sintáctico (YACC/PLY) y traducción dirigida por sintaxis.
4. [`docs/04-final-compiler-report.pdf`](docs/04-final-compiler-report.pdf) — Integración final y generación de código ensamblador/objeto.

---

## Equipo de desarrollo (Team 01)

* **Cano Nieto Carlos Arturo**
* **Cortés Bolaños Ángel David**
* **Martínez García Luis Ángel**
* **Rodríguez Jaramillo Alejandro**
* **Urbano Meza Joseph Gael**
