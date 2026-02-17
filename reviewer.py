from analyzer import run_pylint, run_radon

def calculate_score(pylint_output):

    score = 10

    if "unused-variable" in pylint_output:
        score -= 2

    if "missing-function-docstring" in pylint_output:
        score -= 1

    if "invalid-name" in pylint_output:
        score -= 1

    return max(score, 0)


def review_code(filee):

    print("Analyzing code...\n")

    pylint_result = run_pylint(filee)
    radon_result = run_radon(filee)

    score = calculate_score(pylint_result)

    print("Code Quality Score:", score, "/10\n")

    print("Pylint Report:\n")
    print(pylint_result)

    print("\nComplexity Report:\n")
    print(radon_result)


if __name__ == "__main__":

    file = input("Enter Python file name: ")

    review_code(file)
