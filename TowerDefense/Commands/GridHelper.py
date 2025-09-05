from Variables.GlobalVariables import GRID_SIZE

def snap_to_grid(x, y, grid_size=GRID_SIZE):
    return (x // grid_size) * grid_size + grid_size // 2, (y // grid_size) * grid_size + grid_size // 2
