import zstandard as zstd

input_file = "lichess_db_standard_rated_2019-03.pgn.zst"
output_file = "games.pgn"

with open(input_file, 'rb') as compressed:
    dctx = zstd.ZstdDecompressor()
    with open(output_file, 'wb') as out:
        dctx.copy_stream(compressed, out)