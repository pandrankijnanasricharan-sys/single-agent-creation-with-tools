"""A safe arithmetic calculator tool (no eval or arbitrary code execution)."""
import ast
import operator
from typing import Union

Number = Union[int, float]

_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
}
_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _evaluate(node) -> Number:
    if isinstance(node, ast.Expression):
        return _evaluate(node.body)

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        if isinstance(node.value, bool):
            raise ValueError("Boolean values are not valid calculator inputs.")
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        left = _evaluate(node.left)
        right = _evaluate(node.right)
        if isinstance(node.op, ast.Pow):
            raise ValueError("Use the ** operator only through the supported power syntax.")
        return _BINARY_OPERATORS[type(node.op)](left, right)

    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
        left = _evaluate(node.left)
        right = _evaluate(node.right)
        if abs(right) > 10 or abs(left) > 1_000_000:
            raise ValueError("Power operation is too large.")
        return operator.pow(left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        return _UNARY_OPERATORS[type(node.op)](_evaluate(node.operand))

    raise ValueError("Only numbers and basic arithmetic operators (+, -, *, /, //, %, **) are allowed.")


def calculate(expression: str) -> str:
    """Evaluate a basic arithmetic expression safely.

    Args:
        expression: Arithmetic expression such as "(1250 * 0.18) + 1250".
    """
    try:
        if not expression or len(expression) > 200:
            return "Error: provide an arithmetic expression of at most 200 characters."
        tree = ast.parse(expression, mode="eval")
        if sum(1 for _ in ast.walk(tree)) > 50:
            return "Error: expression is too complex."
        result = _evaluate(tree)
        if isinstance(result, float):
            if result != result or result in (float("inf"), float("-inf")):
                return "Error: result is not a finite number."
            result = round(result, 10)
        return f"Result: {result}"
    except ZeroDivisionError:
        return "Error: division by zero is not allowed."
    except (SyntaxError, ValueError, TypeError, OverflowError) as exc:
        return f"Error: {exc}"
