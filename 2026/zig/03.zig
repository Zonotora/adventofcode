/// Zig: 0.17.0
const std = @import("std");

const Tree = struct {
    x: isize,
    y: isize,
};

fn rotate(trees: []Tree, tx: isize, ty: isize, ox: isize, oy: isize) ?Tree {
    const x = ox - tx;
    const y = oy - ty;
    const nx = -y;
    const ny = x;
    const cx = tx + nx;
    const cy = ty + ny;

    for (trees) |tree| {
        if (tree.x == cx and tree.y == cy) return .{ .x = cx, .y = cy };
    }
    return null;
}

pub fn main(init: std.process.Init) !void {
    const io = init.io;
    const allocator = init.gpa;

    const file = try std.Io.Dir.cwd().openFile(io, "../input/03", .{});

    var trees: std.ArrayList(Tree) = .empty;
    defer trees.deinit(allocator);

    var buf: [4096]u8 = undefined;
    var reader = file.reader(io, &buf);

    var i: isize = 0;
    while (true) {
        const raw_line = reader.interface.takeDelimiter('\n') catch break;
        if (reader.atEnd()) break;
        if (raw_line) |line| {
            for (0..line.len) |j| {
                if (line[j] == '#') {
                    try trees.append(allocator, .{ .x = @intCast(j), .y = i });
                }
            }
        }
        i += 1;
    }

    var ans1: usize = 0;
    var ans2: usize = 0;
    while (trees.pop()) |tree| {
        for (trees.items) |other| {
            if (rotate(trees.items, tree.x, tree.y, other.x, other.y)) |t| {
                if (rotate(trees.items, t.x, t.y, tree.x, tree.y)) |_| {
                    ans2 += 1;

                    if ((tree.x == other.x and tree.y == t.y) or (tree.y == other.y and tree.x == t.x)) {
                        ans1 += 1;
                    }
                }
            }
        }
    }
    std.debug.print("{}\n", .{ans1});
    std.debug.print("{}\n", .{ans2});
}
