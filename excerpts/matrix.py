from typing import List, Tuple, Optional
import random
import math

class Matrix:
    def __init__(self, values: List[Tuple[int]] = []):
        if not Matrix.is_valid(values):
            raise ValueError(
                'All rows must have the same number of columns and ' +
                'n_row = n_col = 1 is not allowed as it is a scalar'
            )
        self.__values = values
        self.__dim = len(values), len(values[0])
    
    @staticmethod
    def is_valid(data: List[Tuple[int]]) -> bool:
        if not data or (len(data) == 1 and len(data[0]) == 1):
            return False
        
        expected_n_rows = len(data[0])
        for row in data[1:]:
            if len(row) != expected_n_rows:
                return False

        return True

    @staticmethod
    def random(rows: int = 3, cols: int = 3, _max: int = 99) -> 'Matrix':
        values = [tuple(random.randint(0, _max) for _ in range(cols)) for _ in range(rows)]
        return Matrix(values)
    
    @property
    def n_rows(self) -> int:
        return self.__dim[0]
    
    @property
    def n_cols(self) -> int:
        return self.__dim[1]
    
    @property
    def type(self) -> str:
        return f"{self.n_rows} x {self.n_cols}"
    
    @property
    def values(self) -> List[Tuple[int]]:
        return self.__values
    
    @property
    def diag_size(self) -> int:
        return min(self.n_rows, self.n_cols)
    
    @property
    def determinant(self) -> Optional[int]:
        if not self.is_quadratic():
            return None

        if self.n_rows == 2:
            main_diag = self.get_elem(1, 1) * self.get_elem(2, 2)
            secondary_diag = self.get_elem(1, 2) * self.get_elem(2, 1)
            return main_diag - secondary_diag

        # Using Gaussian Elimination for determinants:
        # https://en.wikipedia.org/wiki/Leibniz_formula_for_determinants
        n, sign = self.n_rows, 1
        dupl_version = self.duplicate()

        for i in range(n):
            # Find the pivot
            pivot_row = max(range(i, n), key=lambda r: abs(dupl_version.get_elem(r + 1, i + 1)))
            if dupl_version.get_elem(pivot_row + 1, i + 1) == 0:
                return 0

            # Swap rows if necessary
            if pivot_row != i:
                dupl_version.swap_rows(i, pivot_row)
                sign *= -1

            # Eliminate below
            for j in range(i + 1, n):
                factor = dupl_version.get_elem(j + 1, i + 1) / dupl_version.get_elem(i + 1, i + 1)
                for k in range(i, n):
                    dupl_version.set_elem(
                        j + 1,
                        k + 1,
                        dupl_version.get_elem(j + 1, k + 1) - factor * dupl_version.get_elem(i + 1, k + 1)
                    )

        d = sign
        for i in range(n):
            d *= dupl_version.get_elem(i + 1, i + 1)
        return d

    def __get_value(self, row_idx, col_idx) -> int:
        if row_idx < 0 or col_idx < 0:
            raise ValueError("Row or column index cannot be negative")
        
        if row_idx >= self.n_rows:
            raise IndexError(f"Row index exceeds the row length of the ({self.type}) matrix")
        elif col_idx >= self.n_cols:
            raise IndexError(f"Column index exceeds the column length of the ({self.type}) matrix")

        return self.__values[row_idx][col_idx]
    
    def __has_all_0s_outer_diag(self) -> bool:
        i = 1
        while i <= self.n_rows:
            j = 1
            while j <= self.n_cols:
                if i != j and self.get_elem(i, j) != 0:
                    return False
                j += 1
            i += 1
        return True
    
    def __has_all_0s_above_diag(self) -> bool:
        i = 1
        while i <= math.ceil(self.diag_size / 2):
            j = i + 1
            while j <= self.n_cols:
                if self.get_elem(i, j) != 0:
                    return False
                j += 1
            i += 1
        return True

    def __has_all_0s_below_diag(self) -> bool:
        i = math.ceil(self.diag_size / 2)
        while i <= self.n_rows:
            j = 1
            while j <= math.ceil(self.diag_size / 2):
                if i != j and self.get_elem(i, j) != 0:
                    return False
                j += 1
            i += 1
        return True
    
    def is_quadratic(self) -> bool:
        return self.n_rows == self.n_cols

    def is_diagonal(self) -> bool:
        if not self.is_quadratic():
            return False
        return self.__has_all_0s_outer_diag() and any(self.get_main_diagonal())
    
    def is_identity(self) -> bool:
        if not self.is_quadratic():
            return False
        all_1s_diag = all(map(lambda e: e == 1, self.get_main_diagonal()))
        return self.__has_all_0s_outer_diag() and all_1s_diag
    
    def is_triangular(self) -> bool:
        if not self.is_quadratic():
            return False
        return self.__has_all_0s_above_diag() or self.__has_all_0s_below_diag()
    
    def is_lower_triangular(self):
        return self.is_quadratic() and self.__has_all_0s_above_diag()
    
    def is_upper_triangular(self):
        return self.is_quadratic() and self.__has_all_0s_below_diag()
    
    def is_invertible(self):
        return self.is_quadratic() and self.determinant != 0

    def get_elem(self, i: int, j: int) -> int:
        return self.__get_value(i - 1, j - 1)
    
    def set_elem(self, i: int, j: int, value: int) -> None:
        if 1 > i > self.n_rows or 1 > j > self.n_cols:
            raise IndexError("Row or column index out of range.")
        row_as_list = list(self.__values[i - 1])
        row_as_list[j - 1] = value
        self.__values[i - 1] = tuple(row_as_list)

    def swap_rows(self, row_1: int, row_2: int) -> None:
        if 1 > row_1 > self.n_rows or 1 > row_2 > self.n_cols:
            raise IndexError("Row index out of bounds.")
        self.__values[row_1 - 1], self.__values[row_2 - 1] = self.__values[row_2 - 1], self.__values[row_1 - 1]
    
    def duplicate(self) -> 'Matrix':
        m: List[Tuple[int]] = []
        for i in range(1, self.n_rows + 1):
            row = tuple(self.get_elem(i, j) for j in range(1, self.n_cols + 1))
            m.append(row)
        return Matrix(m)

    """
    The main diagonal of a matrix consists of the elements where the row index
    equals the column index. For a non-quadratic matrix, this is limited to the
    smaller dimension of the matrix.

    Parameters:
    i (int): Defaults to 1, where i = row_idx = col_idx

    Returns:
    tuple[int]: the main diagonal from i to min(n_rows, n_cols)
    """
    def get_main_diagonal(self) -> List[int]:
        diag_values = []
        i = 1
        while i <= self.diag_size:
            diag_values.append(self.get_elem(i, i))
            i += 1
        return diag_values


# A = Matrix([(1, 0, 0), (0, 5, 0), (0, 0, -1)])
A = Matrix.random(4, 4)
print(A.values, end="\n\n")
print(f"Type: {A.type}")
print(f"Determinant: {A.determinant:.2f}")
