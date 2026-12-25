"""Virtual topology: arrange sensor nodes as a grid and find neighbours."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
size = comm.Get_size()

columns = 2
rows = size // columns
if rows * columns != size:
    raise SystemExit("Run with an even number of processes, e.g. 4.")

grid = comm.Create_cart((rows, columns), periods=(False, False), reorder=False)
rank = grid.Get_rank()
row, col = grid.Get_coords(rank)
up, down = grid.Shift(0, 1)
left, right = grid.Shift(1, 1)


def show(node):
    return "none" if node == MPI.PROC_NULL else node


print(f"Node {rank} at ({row},{col}): up={show(up)} down={show(down)} "
      f"left={show(left)} right={show(right)}", flush=True)
