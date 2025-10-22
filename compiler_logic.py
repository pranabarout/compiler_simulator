import ast
import dis

def compiler_simulator(source_code):
    result = {}

    # Lexical Analysis (tokens)
    import tokenize, io
    tokens = []
    for tok in tokenize.generate_tokens(io.StringIO(source_code).readline):
        tokens.append(str(tok))
    result["Lexical Analysis"] = "\n".join(tokens)

    # Syntax Analysis
    try:
        tree = ast.parse(source_code)
        result["Syntax Tree"] = ast.dump(tree, indent=4)
    except Exception as e:
        result["Syntax Tree"] = f"Syntax Error: {e}"
        return result

    # Semantic Analysis (simple variable check)
    assigned = set()
    used = set()

    class Analyzer(ast.NodeVisitor):
        def visit_Assign(self, node):
            for t in node.targets:
                if isinstance(t, ast.Name):
                    assigned.add(t.id)
            self.generic_visit(node)

        def visit_Name(self, node):
            if isinstance(node.ctx, ast.Load):
                used.add(node.id)
            self.generic_visit(node)

    Analyzer().visit(tree)
    undeclared = used - assigned
    result["Semantic Analysis"] = (
        "No undeclared variables found."
        if not undeclared else f"Undeclared variables: {undeclared}"
    )

    # Intermediate Code (three-address)
    tac = []
    temp = 1
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp):
            tac.append(f"t{temp} = {ast.unparse(node.left)} {node.op.__class__.__name__} {ast.unparse(node.right)}")
            temp += 1
    result["Intermediate Code"] = "\n".join(tac) or "No TAC generated."

    # Optimization (constant folding)
    optimized = compile(source_code, "<string>", "exec")
    result["Optimized Code"] = source_code  # simple placeholder

    # Code Generation (pseudo-assembly)
    asm = []
    for line in source_code.splitlines():
        if "=" in line:
            left, right = line.split("=")
            asm.append(f"LOAD {right.strip()}")
            asm.append(f"STORE {left.strip()}")
    result["Assembly Code"] = "\n".join(asm) or "No assembly generated."

    # Bytecode
    result["Bytecode"] = dis.code_info(optimized)

    return result
