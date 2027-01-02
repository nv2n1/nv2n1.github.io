---
title: "unzxc(1)"
name: "unzxc"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unzxc/"
description: "unzxc"
---

<h2>zxc(1)</h2> <h3>NAME</h3>
<p><b>zxc</b>, <b>unzxc</b> - Compress or decompress .zxc files</p> <h3>SYNOPSIS</h3>
<p><b>zxc</b> [<i>OPTIONS</i>] [<i>INPUT-FILE</i>] [<i>OUTPUT-FILE</i>]</p>
<p><b>unzxc</b> is equivalent to <b>zxc -d</b>.</p> <h3>DESCRIPTION</h3>
<p><b>zxc</b> is a command-line interface for the ZXC compression library, a high-performance lossless compression algorithm optimized for maximum decompression throughput.</p>
<p><b>zxc</b> is designed for the <i>“Write Once, Read</i> <i>Many”</i> paradigm. It trades compression speed to generate a bitstream specifically structured to maximize decompression speed, effectively offloading complexity from the decoder to the encoder. It aims to provide very high decompression speeds across modern architectures while maintaining competitive compression ratios. ZXC is particularly suited for scenarios such as Game Assets, Firmware or App Bundles where data is compressed once on a build server and decompressed millions of times on user devices.</p>
<p>By default, <b>zxc</b> compresses a single <i>INPUT-FILE</i>. If no <i>OUTPUT-FILE</i> is provided, <b>zxc</b> will automatically append the .zxc extension to the input filename. If no <i>INPUT-FILE</i> is provided, <b>zxc</b> will read from standard input (stdin) and write to standard output (stdout).</p> <h3>STANDARD MODES</h3>
<dl> 
<dt><b>-z</b>, <b>–compress</b></dt> 
<dd>Compress FILE. This is the default mode if no mode is specified.</dd> 
<dt><b>-d</b>, <b>–decompress</b></dt> 
<dd>Decompress FILE. This is the default mode when <b>zxc</b> is invoked under the name <b>unzxc</b> (typically an installed symlink). An explicit mode flag still takes precedence.</dd> 
<dt><b>-l</b>, <b>–list</b></dt> 
<dd>List archive information, including compressed size, uncompressed size, compression ratio, checksum method, and dictionary ID (if any). Also accepts a .zxd dictionary file, in which case it prints the dictionary’s dict_id.</dd> 
<dt><b>–train</b></dt> 
<dd>Train a dictionary from the input <i>FILE</i>s given as training samples. The output path is set with <b>-o</b> (see <b>–output</b>); when <b>-o</b> is omitted, the dictionary is written to dictionary_&lt;dict_id&gt;.zxd in the current directory. See <b>DICTIONARIES</b>.</dd> 
<dt><b>-t</b>, <b>–test</b></dt> 
<dd>Test the integrity of a compressed FILE. It decodes the file and verifies its checksum (if present) without writing any output.</dd> 
<dt><b>-b</b>, <b>–bench</b> [<i>N</i>]</dt> 
<dd>Benchmark in-memory performance. Loads the input file entirely into RAM and measures raw algorithm throughput (default duration is 5 seconds).</dd>
</dl> <h3>OPTIONS</h3>
<dl> 
<dt><b>-m</b>, <b>–multiple</b></dt> 
<dd>Process multiple files at once. When specified, all subsequent non-option arguments are treated as input files. For each input file, a corresponding .zxc file is created (or decompressed into its original name). Output cannot be written to standard output (stdout) when this mode is enabled.</dd> 
<dt><b>-r</b>, <b>–recursive</b></dt> 
<dd>Recursively process directories. When specified, any directory listed as an argument will be traversed, and all regular files within it will be processed (compressed or decompressed). This option implicitly enables --multiple mode.</dd> 
<dt><b>-1</b>..<b>-7</b></dt> 
<dd>Set the compression level from 1 (fastest compression) to 7 (maximum density).</dd>
</dl>
<ul> <li><b>-1, -2 (Fast):</b> Optimized for real-time assets or when compression speed is a priority.</li> <li><b>-3 (Default):</b> Balanced middle-ground offering efficient compression and superior ratio to fast codecs.</li> <li><b>-4, -5 (Compact):</b> Better ratio than LZ4 with faster decoding than Zstd. Suited for embedded systems and firmware.</li> <li><b>-6 (Max):</b> Beats LZ4-HC on both axes — better ratio <i>and</i> faster decode — while staying in the multi-GB/s decode class. Best for archival and write-once / read-many workloads where compression time is amortized over many reads.</li> <li><b>-7 (Ultra):</b> Maximum density. A deep optimal parse plus Huffman-coded literals <i>and</i> tokens (11-bit codes, decoded via the SIMD-merge PivCo layout) push the ratio past zstd -1 while still decoding several times faster than it. Choose it when storage or bandwidth dominates but decode must stay fast; compression is the slowest tier.</li>
</ul>
<dl> 
<dt><b>-T</b>, <b>–threads</b> <i>N</i></dt> 
<dd>Set the number of threads to use for compression and decompression. A value of 0 means auto-detection based on the number of available CPU cores.</dd> 
<dt><b>-B</b>, <b>–block-size</b> <i>SIZE</i></dt> 
<dd>Set the compression block size. <i>SIZE</i> must be a power of two between <b>4K</b> and <b>2M</b> (e.g. 4K, 64K, 256K, 512K, 1M). Smaller blocks reduce memory usage and improve random-access decompression; larger blocks generally yield better compression ratios. The default is <b>512K</b>, tuned for bulk/archival workloads where ratio and decompression throughput matter most. This option is only meaningful during compression; the block size is stored in the archive header and automatically used during decompression.</dd> 
<dt><b>-C</b>, <b>–checksum</b></dt> 
<dd>Enable block hashing during compression using the rapidhash algorithm. Recommended for data integrity validation. Checksum verification is automatically performed during extraction when enabled.</dd> 
<dt><b>-N</b>, <b>–no-checksum</b></dt> 
<dd>Explicitly disable checksum generation.</dd> 
<dt><b>-D</b>, <b>–dict</b> <i>FILE</i></dt> 
<dd>Use a pre-trained dictionary (.zxd) for compression or decompression. On compression, the archive records the dictionary’s dict_id in its header. On decompression, <b>-D</b> is <b>required</b> for any archive that was compressed with a dictionary — there is no auto-lookup; without it, decompression fails with a dictionary-required error (see <b>DICTIONARIES</b>).</dd> 
<dt><b>-o</b>, <b>–output</b> <i>FILE</i></dt> 
<dd>Write output to <i>FILE</i>. For compression/decompression this overrides the positional <i>OUTPUT-FILE</i> (single-file mode only); when omitted the output name is derived from the input. For <b>–train</b> it sets the dictionary path: if <i>FILE</i> is a directory (or ends with a path separator) the dictionary is saved inside it as dictionary_&lt;dict_id&gt;.zxd, otherwise <i>FILE</i> is used verbatim; when omitted the dictionary is written to dictionary_&lt;dict_id&gt;.zxd in the current directory.</dd> 
<dt><b>-S</b>, <b>–seekable</b></dt> 
<dd>Append a seek table to the archive during compression. This transforms the file into a random-access format (Seekable Archive), allowing the decoder to instantly locate and decompress specific blocks in O(1) time without reading the entire file. Ideal for compressed filesystems, game assets, and log analysis.</dd> 
<dt><b>-k</b>, <b>–keep</b></dt> 
<dd>Keep the input file after an in-place compression or decompression. By default the input is removed <b>only</b> when its output name is auto-derived (e.g. file → file.zxc). When the output is named explicitly — with <b>-o</b> or a positional <i>OUTPUT-FILE</i> — the input is always kept, so this flag is only needed for the in-place case.</dd> 
<dt><b>-f</b>, <b>–force</b></dt> 
<dd>Force overwrite of the <i>OUTPUT-FILE</i> if it already exists.</dd> 
<dt><b>-c</b>, <b>–stdout</b></dt> 
<dd>Force writing to standard output (stdout), even if it is the console.</dd> 
<dt><b>-v</b>, <b>–verbose</b></dt> 
<dd>Enable verbose logging mode. Outputs more detailed information during operations.</dd> 
<dt><b>-q</b>, <b>–quiet</b></dt> 
<dd>Enable quiet mode, suppressing all non-error output (such as progress bars or real-time statistics).</dd> 
<dt><b>-j</b>, <b>–json</b></dt> 
<dd>Output results in JSON format. This is particularly useful for scripting, benchmarking, and the --list mode.</dd> 
<dt><b>–progress</b> <i>MODE</i></dt> 
<dd>Control the progress display: <b>auto</b> (default) shows a progress bar on the standard error stream when it is a terminal and the file is larger than 1 MB; <b>always</b> forces progress reporting even when standard error is not a terminal (updates are then printed one per line, at most once per second) or when the size is unknown (stdin input); <b>never</b> disables it. <b>-q</b> suppresses progress regardless of this option.</dd>
</dl> <h3>SPECIAL OPTIONS</h3>
<dl> 
<dt><b>-V</b>, <b>–version</b></dt> 
<dd>Display the version of the zxc library and the compiled architecture information, then exit.</dd> 
<dt><b>-h</b>, <b>–help</b></dt> 
<dd>Display a help message and exit.</dd>
</dl> <h3>DICTIONARIES</h3>
<p>For workloads compressed in small blocks (4K–128K), a pre-trained dictionary can dramatically improve the compression ratio. The dictionary prefills the LZ77 window at the start of every block, so the benefit is per-block: the smaller the block, the more it relies on the dictionary for early matches.</p>
<p>Dictionaries are external .zxd files referenced from the archive header by a 32-bit dict_id (a hash of the dictionary content). The .zxd extension is cosmetic; a .zxd file is identified by its magic word, not its name.</p>
<p>When <b>–train</b>’s <b>-o</b> targets a directory (or is omitted, defaulting to the current directory), <b>zxc</b> names the file dictionary_&lt;dict_id&gt;.zxd (the dict_id is the lowercase 8-digit hex reported by zxc -l). On decompression the dictionary is <b>not</b> auto-located: an archive compressed with a dictionary must be decompressed by supplying that dictionary with <b>-D</b>, otherwise decompression fails with a dictionary-required error.</p>
<p>If no matching dictionary can be found (or supplied), decompression fails with a dictionary-required error rather than producing corrupt output.</p> <h3>EXAMPLES</h3>
<p><b>Compress a file:</b> zxc data.txt</p>
<p><b>Compress a file with high density (Level 6, archival):</b> zxc -6 data.bin</p>
<p><b>Compress a file with maximum density (Level 7, Ultra):</b> zxc -7 data.bin</p>
<p><b>Decompress a file:</b> zxc -d data.txt.zxc</p>
<p><b>Decompress a file using the unzxc alias:</b> unzxc data.txt.zxc</p>
<p><b>Compress multiple files independently:</b> zxc -m file1.txt file2.txt file3.txt</p>
<p><b>Compress all files in a directory recursively:</b> zxc -r ./my_folder</p>
<p><b>Decompress all files in a directory recursively:</b> zxc -d -r ./my_folder</p>
<p><b>Decompress a file to standard output:</b> zxc -dc data.txt.zxc &gt; data.txt</p>
<p><b>List archive information:</b> zxc -l data.txt.zxc</p>
<p><b>Compress with a custom block size (64 KB):</b> zxc -B 64K data.bin data.zxc</p>
<p><b>Compress with maximum block size (2 MB):</b> zxc -6 -B 2M data.bin data.zxc</p>
<p><b>Run a benchmark for 10 seconds:</b> zxc -b 10 data.txt</p>
<p><b>Train a dictionary into a directory (saved as</b> <b></b><b>dictionary_&lt;dict_id&gt;.zxd</b><b>):</b> zxc –train -o dicts/ samples/*.json</p>
<p><b>Compress with a dictionary using small blocks:</b> zxc -B 4K -D dicts/dictionary_bc46eec1.zxd input.json</p>
<p><b>Decompress (the dictionary is required, pass it with -D):</b> zxc -d -D dicts/dictionary_bc46eec1.zxd input.json.zxc</p> <h3>BUGS</h3>
<p>Report bugs at <a href="https://github.com/hellobertrand/zxc/issues">https://github.com/hellobertrand/zxc/issues</a>.</p> <h3>AUTHORS</h3>
<p>Bertrand Lebonnois</p> <h3>LICENSE</h3>
<p>BSD 3-Clause License.</p>
