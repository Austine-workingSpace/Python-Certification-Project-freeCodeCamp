def hanoi_solver(n):
    rods = [[i for i in range(n, 0, -1)], [], []]
    moves = []

    def record():
        moves.append(f"{rods[0]} {rods[1]} {rods[2]}")

    def move_disk(source, target):
        rods[target].append(rods[source].pop())
        record()

    def solve(disks, source, auxiliary, target):
        if disks == 1:
            move_disk(source, target)
        else:
            solve(disks - 1, source, target, auxiliary)
            move_disk(source, target)
            solve(disks - 1, auxiliary, source, target)

    record()
    solve(n, 0, 1, 2)

    return "\n".join(moves)