from typing import List, Tuple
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
    def dimension(self) -> str:
        return f"{self.n_rows} x {self.n_cols}"
    
    @property
    def values(self) -> List[Tuple[int]]:
        return self.__values
    
    @property
    def diag_size(self) -> int:
        return min(self.n_rows, self.n_cols)

    def __get_value(self, row_idx, col_idx) -> int:
        if row_idx < 0 or col_idx < 0:
            raise ValueError("Row or column index cannot be negative")
        
        if row_idx >= self.n_rows:
            raise IndexError(f"Row index exceeds the row length of the ({self.dimension}) matrix")
        elif col_idx >= self.n_cols:
            raise IndexError(f"Column index exceeds the column length of the ({self.dimension}) matrix")
        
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

    def get_elem(self, i, j) -> int:
        return self.__get_value(i - 1, j - 1)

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


A = Matrix([(1, 0, 0), (0, 5, 0), (0, 0, -1)])
# A = Matrix.random(5, 5, 0)
print(A.values)
print(A.dimension)
print(A.is_quadratic())
print(A.is_diagonal())
print(A.is_identity())
print(A.is_lower_triangular())
print(A.is_upper_triangular())
