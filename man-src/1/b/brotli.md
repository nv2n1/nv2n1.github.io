---
title: "brotli(1)"
name: "brotli"
section: "1"
letter: "b"
url: "/docs/linux/man/1-brotli/"
description: "brotli(1) – brotli, brcat, unbrotli – compress or decompress files"
---

<p>brotli(1) -- brotli, brcat, unbrotli – compress or decompress files</p> <h2>SYNOPSIS</h2>
<p>brotli [OPTION|FILE]...</p><p>brcat is equivalent to brotli --decompress --concatenated --stdout</p><p>unbrotli is equivalent to brotli --decompress</p><h2>DESCRIPTION</h2>
<p><b>brotli</b> is a generic-purpose lossless compression algorithm that compresses data using a combination of a modern variant of the <b>LZ77</b> algorithm, Huffman coding and 2-nd order context modeling, with a compression ratio comparable to the best currently available general-purpose compression methods. It is similar in speed with deflate but offers more dense compression.</p>
<p><b>brotli</b> command line syntax similar to <b>gzip (1)</b> and <b>zstd (1)</b>. Unlike <b>gzip (1)</b>, source files are preserved by default. It is possible to remove them after processing by using the <b>--rm</b> <i>option</i>.</p>
<p>Arguments that look like “<b>--name</b>” or “<b>--name=value</b>” are <i>options</i>. Every <i>option</i> has a short form “<b>-x</b>” or “<b>-x value</b>”. Multiple short form <i>options</i> could be coalesced:</p>
<dl> 
<dt>•</dt> 
<dd>“<b>--decompress --stdout --suffix=.b</b>” works the same as</dd> 
<dt>•</dt> 
<dd>“<b>-d -s -S .b</b>” and</dd> 
<dt>•</dt> 
<dd>“<b>-dsS .b</b>”</dd>
</dl>
<p><b>brotli</b> has 3 operation modes:</p>
<dl> 
<dt>•</dt> 
<dd>default mode is compression;</dd> 
<dt>•</dt> 
<dd><b>--decompress</b> option activates decompression mode;</dd> 
<dt>•</dt> 
<dd><b>--test</b> option switches to integrity test mode; this option is equivalent to “<b>--decompress --stdout</b>” except that the decompressed data is discarded instead of being written to standard output.</dd>
</dl>
<p>Every non-option argument is a <i>file</i> entry. If no <i>files</i> are given or <i>file</i> is “<b>-</b>”, <b>brotli</b> reads from standard input. All arguments after “<b>--</b>” are <i>file</i> entries.</p>
<p>Unless <b>--stdout</b> or <b>--output</b> is specified, <i>files</i> are written to a new file whose name is derived from the source <i>file</i> name:</p>
<dl> 
<dt>•</dt> 
<dd>when compressing, a suffix is appended to the source filename to get the target filename</dd> 
<dt>•</dt> 
<dd>when decompressing, a suffix is removed from the source filename to get the target filename</dd>
</dl>
<p>Default suffix is <b>.br</b>, but it could be specified with <b>--suffix</b> option.</p>
<p>Conflicting or duplicate <i>options</i> are not allowed.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-#</b>: compression level (0-9); bigger values cause denser, but slower compression</dd> 
<dt>•</dt> 
<dd><b>-c</b>, <b>--stdout</b>: write on standard output</dd> 
<dt>•</dt> 
<dd><b>-d</b>, <b>--decompress</b>: decompress mode</dd> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--force</b>: force output file overwrite</dd> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help</b>: display this help and exit</dd> 
<dt>•</dt> 
<dd><b>-j</b>, <b>--rm</b>: remove source file(s); <b>gzip</b> <b>(1)</b>-like behaviour</dd> 
<dt>•</dt> 
<dd><b>-k</b>, <b>--keep</b>: keep source file(s); <b>zstd</b> <b>(1)</b>-like behaviour</dd> 
<dt>•</dt> 
<dd><b>-n</b>, <b>--no-copy-stat</b>: do not copy source file(s) attributes</dd> 
<dt>•</dt> 
<dd><b>-o FILE</b>, <b>--output=FILE</b> output file; valid only if there is a single input entry</dd> 
<dt>•</dt> 
<dd><b>-q NUM</b>, <b>--quality=NUM</b>: compression level (0-11); bigger values cause denser, but slower compression</dd> 
<dt>•</dt> 
<dd><b>-t</b>, <b>--test</b>: test file integrity mode</dd> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--verbose</b>: increase output verbosity</dd> 
<dt>•</dt> 
<dd><b>-w NUM</b>, <b>--lgwin=NUM</b>: set LZ77 window size (0, 10-24) (default: 24); window size is <b>(pow(2, NUM) - 16)</b>; 0 lets compressor decide over the optimal value; bigger windows size improve density; decoder might require up to window size memory to operate</dd> 
<dt>•</dt> 
<dd><b>-C B64</b>, <b>--comment=B64</b>: set comment; argument is base64-decoded first; when decoding: check stream comment; when encoding: embed comment (fingerprint)</dd> 
<dt>•</dt> 
<dd><b>-D FILE</b>, <b>--dictionary=FILE</b>: use FILE as raw (LZ77) dictionary; same dictionary MUST be used both for compression and decompression</dd> 
<dt>•</dt> 
<dd><b>-K</b>, <b>--concatenated</b>: when decoding, allow concatenated brotli streams as input</dd> 
<dt>•</dt> 
<dd><b>-S SUF</b>, <b>--suffix=SUF</b>: output file suffix (default: <b>.br</b>)</dd> 
<dt>•</dt> 
<dd><b>-V</b>, <b>--version</b>: display version and exit</dd> 
<dt>•</dt> 
<dd><b>-Z</b>, <b>--best</b>: use best compression level (default); same as “<b>-q 11</b>”</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>brotli</b> file format is defined in RFC 7932 (https://www.ietf.org/rfc/rfc7932.txt).</p>
<p><b>brotli</b> is open-sourced under the MIT License (https://opensource.org/licenses/MIT).</p>
<p>Mailing list: https://groups.google.com/forum/#!forum/brotli</p> <h2>BUGS</h2>
<p>Report bugs at: https://github.com/google/brotli/issues</p>
