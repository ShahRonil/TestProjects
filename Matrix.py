import numpy as np
def get_matrix_input(matrix_name="Matrix"):
    print(f"\n--- Input for {matrix_name} ---")
    while True:
        try:
            rows = int(input("Enter the number of rows: "))
            cols = int(input("Enter the number of columns: "))
            if rows <= 0 or cols <= 0:
                print("Dimensions must be positive integers. Try again.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter integers for dimensions.")
    print(f"Enter the elements row by row (separated by spaces):")
    matrix_data = []
    for i in range(rows):
        while True:
            try:
                row_input = input(f"Row {i+1}: ").strip().split()
                if len(row_input) != cols:
                    print(f"Error: Expected {cols} elements, got {len(row_input)}. Re-enter row.")
                    continue
                row = [float(x) for x in row_input]
                matrix_data.append(row)
                break
            except ValueError:
                print("Invalid data. Please enter numbers only.")
    return np.array(matrix_data)
def display_matrix(matrix, name="Result"):
    print(f"\n{name}:")
    if matrix.ndim == 0:
        print(f"  {matrix:.4f}")
    else:
        for row in matrix:
            # Formats numbers nicely to 2 decimal places
            print("  [ " + " ".join(f"{elem:8.2f}" for elem in row) + " ]")

def main():
    print("====================================")
    print("    NumPy Matrix Operations Tool    ")
    print("====================================")
    while True:
        print("\nAvailable Operations:")
        print("1. Matrix Addition (+)")
        print("2. Matrix Subtraction (-)")
        print("3. Matrix Multiplication (*)")
        print("4. Transpose (T)")
        print("5. Determinant (det)")
        print("6. Exit")
        choice = input("\nSelect an operation (1-6): ").strip()
        if choice == '6':
            print("\nThank you for using the Matrix Operations Tool. Goodbye!")
            break
        if choice not in ['1', '2', '3', '4', '5']:
            print("Invalid choice! Please select a valid option from 1 to 6.")
            continue
        if choice in ['4', '5']:
            A = get_matrix_input("Matrix A")
            display_matrix(A, "Original Matrix A")
            if choice == '4':
                result = np.transpose(A)
                display_matrix(result, "Transposed Matrix")         
            elif choice == '5':
                if A.shape[0] != A.shape[1]:
                    print("\n❌ Error: Determinant can only be calculated for SQUARE matrices.")
                else:
                    det = np.linalg.det(A)
                    print(f"\nDeterminant of the matrix: {det:.4f}")
        elif choice in ['1', '2', '3']:
            A = get_matrix_input("Matrix A")
            display_matrix(A, "Matrix A")        
            B = get_matrix_input("Matrix B")
            display_matrix(B, "Matrix B")
            if choice == '1':
                if A.shape == B.shape:
                    result = np.add(A, B)
                    display_matrix(result, "Result (A + B)")
                else:
                    print(f"\n❌ Error: Matrices must have identical dimensions for addition. Got {A.shape} and {B.shape}.")
            elif choice == '2':
                if A.shape == B.shape:
                    result = np.subtract(A, B)
                    display_matrix(result, "Result (A - B)")
                else:
                    print(f"\n❌ Error: Matrices must have identical dimensions for subtraction. Got {A.shape} and {B.shape}.")
            elif choice == '3':
                if A.shape[1] == B.shape[0]:
                    result = np.dot(A, B)
                    display_matrix(result, "Result (A * B)")
                else:
                    print(f"\n❌ Error: Columns of Matrix A ({A.shape[1]}) must match Rows of Matrix B ({B.shape[0]}) for multiplication.")        
        print("\n" + "="*40)

if __name__ == "__main__":
    main()