"""Point-to-point: each sensor sends its moisture reading to the control room (rank 0)."""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

if rank == 0:
    for source in range(1, size):
        moisture = comm.recv(source=source)
        print(f"Control room: field {source} moisture = {moisture}%")
else:
    comm.send(30 + rank * 5, dest=0)
