import numpy as np

class SubsequenceMatrix:
    def __init__(self, input1: str, input2: str):
        """Precondition: input1 and input2 are strings
        Postcondition: returns a class object with a dynamic programming matrix's inputs, LCS matrix, longest length,
        and longest subsequence cached.
        Note: this class is immutable by nature. If different
        parameters are desired, then you should instantiate a new object."""
        # represents the row labels of the matrix, which is the reverse of input1
        self._input1 = np.array([c for c in reversed(input1)], dtype='U1')
        # represents the column labels of the matrix, which is the reverse of input2
        self._input2 = np.array([c for c in reversed(input2)], dtype='U1')
        # dynamic programming matrix, awaiting caching
        self._matrix = self._make_matrix()
        # longest shared subsequence length, awaiting caching
        self._longest_len = int(self._matrix[-1][-1])
        # longest shared subsequence, awaiting caching
        self._longest_subsequence = self._make_longest_subsequence()

    def _make_matrix(self):
        """Precondition: Class was instantiated with valid parameters.
        Postcondition: returns the dynamic programming matrix for caching."""

        # initialize the matrix with a space for the empty string plus all the row/column labels
        matrix_row_len = len(self._input1) + 1
        matrix_col_len = len(self._input2) + 1

        matrix = np.zeros((matrix_row_len, matrix_col_len), dtype=np.uint8)

        for i in range(1, matrix_row_len):
            for j in range(1, matrix_col_len):
                current_row_char = self._input1[i - 1]
                current_col_char = self._input2[j - 1]

                new_value = None
                if current_row_char == current_col_char:
                    new_value = matrix[i-1][j-1] + 1
                else:
                    new_value = max(matrix[i-1][j], matrix[i][j-1])

                matrix[i][j] = new_value

        return matrix

    def _make_longest_subsequence(self) -> str:
        """Precondition: class object had valid instantiation.
        Postcondition: returns longest common subsequence of the inputs, or a message that no such sequence exists."""
        highest_value = self.get_longest_len()
        current_value = highest_value

        i = self._matrix.shape[0] - 1
        j = self._matrix.shape[1] - 1

        output_list = []

        # Starting from the last character, we travel left in the matrix as long as possible
        # without going to a decreasing cell value. Then we travel up as long as possible
        # without a decreasing cell value. Then we add the character there to output and go up-left
        while i > 0 and j > 0:
            if self._matrix[i][j - 1] == current_value:
                j -= 1
            elif self._matrix[i - 1][j] == current_value:
                i -= 1
            else:
                subsequence_char = self._input1[i - 1]
                output_list.append(subsequence_char)
                i -= 1
                j -= 1
                current_value = self._matrix[i][j]

        if len(output_list) <= 0:
            return "No shared characters in input strings."
        else:
            return "".join(output_list)

    def get_longest_subsequence(self) -> str:
        """Returns the length of the longest subsequence."""
        return self._longest_subsequence

    def get_longest_len(self) -> int:
        """Returns the length of the longest common subsequence of the inputs."""
        return self._longest_len

    def __str__(self):
        """Returns the string representation of the dynamic programming matrix."""
        return str(self._matrix)


def get_user_input():
    user_input = input("Enter two space-delimited strings to find the longest shared "
                           + "subsequence, or type \"q\" to quit:\n")

    # input is valid if the user typed q for quit or typed two strings for comparison
    is_valid = lambda data: data == "q" or len(data.split()) == 2

    while not is_valid(user_input):
        print("That was neither the letter \"q\" nor was it exactly two strings.")

        user_input = input("Enter two space-delimited strings to find the longest shared "
                           + "subsequence, or type \"q\" to quit:\n")

    return user_input


def main():
    user_input = get_user_input()
    while user_input != "q":
        input1, input2 = user_input.split()
        matrix = SubsequenceMatrix(input1, input2)
        print("LCS Table:\n" + str(matrix))
        print(f"Longest common subsequence: {matrix.get_longest_subsequence()}")
        user_input = get_user_input()
    print("Thank you for using this program.")


if __name__ == "__main__":
    main()
