const std = @import("std");
const input = @embedFile("../input/01");
const expect = std.testing.expect;


test "part1" {
    // var file = try std.fs.cwd().openFile("../input/01", .{});
    // defer file.close();

    // var buf_reader = std.io.bufferedReader(file.reader());
    // var in_stream = buf_reader.reader();

    // var buf: [1024]u8 = undefined;
    // while (try in_stream.readUntilDelimiterOrEof(&buf, '\n')) |line| {

    //     std.debug.print(".\n", .{line});
    //     std.fmt.parseInt(u32, )
    // }

    var it = std.mem.tokenizeScalar(u8, input, '\n');
    while (it.next()) |token| {
        // token;
        std.debug.print(".\n", .{token});
    }

    try expect(false);
}