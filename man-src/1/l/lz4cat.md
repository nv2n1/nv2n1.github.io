---

title: "lz4cat(1)"
name: "lz4cat"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lz4cat/"
description: "lz4 – lz4, unlz4, lz4cat - Compress or decompress .lz4 files"
---

<p><b>lz4</b> - lz4, unlz4, lz4cat - Compress or decompress .lz4 files</p> <h2>SYNOPSIS</h2>
<p>lz4 [OPTIONS] [-|INPUT-FILE] OUTPUT-FILE</p><p>unlz4 is equivalent to lz4 -d</p><p>lz4cat is equivalent to lz4 -dcfm</p><p>When writing scripts that need to decompress files, it is recommended to always use the name lz4 with appropriate arguments (lz4 -d or lz4 -dc) instead of the names unlz4 and lz4cat.</p><h2>DESCRIPTION</h2>
<p><b>lz4</b> is a CLI based on <b>liblz4</b>, an extremely fast implementation of lossless compression algorithm. It provides a default compression speed of typically &gt; 500 MB/s per core. Speed can traded for higher compression ratio, by increasing the compression level parameter. While decompression is single-threaded, it reaches multiple GB/s, generally fast enough to be I/O bound. <b>lz4</b> native file format is the <b>.lz4</b> format.</p> <h3>Difference between lz4 and gzip</h3>
<p><b>lz4</b> supports a command line syntax similar <i>but not identical</i> to <b><a href="/docs/linux/man/1-gzip/">gzip</a>(1)</b>. Differences are :</p>
<ul> <li><b>lz4</b> compresses a single file by default (see <b>-m</b> for multiple files)</li> <li><b>lz4 file1 file2</b> means : compress file1 <i>into</i> file2</li> <li><b>lz4 file.lz4</b> will default to decompression (use <b>-z</b> to force compression)</li> <li><b>lz4</b> preserves original files (see <b>--rm</b> to erase source file on completion)</li> <li><b>lz4</b> shows real-time notification statistics during compression or decompression of a single file (use <b>-q</b> to silence them)</li> <li>When no destination is specified, result is sent on implicit output, which depends on <b>stdout</b> status. When <b>stdout</b> <i>is Not the console</i>, it becomes the implicit output. Otherwise, if <b>stdout</b> is the console, the implicit output is <b>filename.lz4</b>.</li> <li>It is considered bad practice to rely on implicit output in scripts. because the script´s environment may change. Always use explicit output in scripts. <b>-c</b> ensures that output will be <b>stdout</b>. Conversely, providing a destination name, or using <b>-m</b> ensures that the output will be either the specified name, or <b>filename.lz4</b> respectively.</li>
</ul>
<dl> 
 

</dl>
<p>Default behaviors can be modified by opt-in commands, detailed below.</p>
<ul> <li><b>lz4 -m</b> makes it possible to provide multiple input filenames, which will be compressed into files using suffix <b>.lz4</b>. Progress notifications become disabled by default (use <b>-v</b> to enable them). This mode has a behavior which more closely mimics <b>gzip</b> command line, with the main remaining difference being that source files are preserved by default.</li> <li>Similarly, <b>lz4 -m -d</b> can decompress multiple <b>*.lz4</b> files.</li> <li>It´s possible to opt-in to erase source files on successful compression or decompression, using <b>--rm</b> command.</li> <li>Consequently, <b>lz4 -m --rm</b> features a behavior closer to the <b>gzip</b> one.</li>
</ul>
<dl> 
 

</dl> <h3>Concatenation of .lz4 files</h3>
<p>It is possible to concatenate <b>.lz4</b> files as is. <b>lz4</b> will decompress such files as if they were a single <b>.lz4</b> file. For example:</p>
<dl> 
 
<dd> <pre>lz4 file1  &gt; foo.lz4
lz4 file2 &gt;&gt; foo.lz4</pre> </dd> 
 

</dl>
<p>Then <b>lz4cat foo.lz4</b> is equivalent to <b>cat file1 file2</b>.</p> <h2>OPTIONS</h2> <h3>Short commands concatenation</h3>
<p>In some cases, some options can be expressed using short command <b>-x</b> or long command <b>--long-word</b>. Short commands can be concatenated together. For example, <b>-d -c</b> is equivalent to <b>-dc</b>. Long commands cannot be concatenated. They must be clearly separated by a space.</p> <h3>Multiple commands</h3>
<p>When multiple contradictory commands are issued on a same command line, only the latest one will be applied.</p> <h3>Operation mode</h3>
<dl> 
<dt><b>-z</b> <b>--compress</b></dt> 
<dd>Compress. This is the default operation mode when no operation mode option is specified, no other operation mode is implied from the command name (for example, <b>unlz4</b> implies <b>--decompress</b>), nor from the input file name (for example, a file extension <b>.lz4</b> implies <b>--decompress</b> by default). <b>-z</b> can also be used to force compression of an already compressed <b>.lz4</b> file.</dd> 
<dt><b>-d</b> <b>--decompress</b> <b>--uncompress</b></dt> 
<dd>Decompress. <b>--decompress</b> is also the default operation when the input filename has an <b>.lz4</b> extension.</dd> 
<dt><b>-t</b> <b>--test</b></dt> 
<dd>Test the integrity of compressed <b>.lz4</b> files. The decompressed data is discarded. No files are created nor removed.</dd> 
<dt><b>-b#</b></dt> 
<dd>Benchmark mode, using <b>#</b> compression level.</dd> 
<dt><b>--list</b></dt> 
<dd>List information about .lz4 files. For detailed information on files with multiple frames, use <b>-v</b>. <b>--list</b> automatically triggers <b>-m</b> modifier.</dd>
</dl> <h3>Operation modifiers</h3>
<dl> 
<dt><b>-#</b></dt> 
<dd>Compression level, with # being any value from 1 to 12. Higher values trade compression speed for compression ratio. Values above 12 are considered the same as 12. Recommended values are 1 for fast compression (default), and 9 for high compression. Speed/compression trade-off will vary depending on data to compress. Decompression speed remains fast at all settings.</dd> 
<dt><b>--fast[=#]</b></dt> 
<dd>Switch to ultra-fast compression levels. The higher the value, the faster the compression speed, at the cost of some compression ratio. If <b>=#</b> is not present, it defaults to <b>1</b>. This setting overrides compression level if one was set previously. Similarly, if a compression level is set after <b>--fast</b>, it overrides it.</dd> 
<dt><b>--best</b></dt> 
<dd>Set highest compression level. Same as -12.</dd> 
<dt><b>-T#</b>, <b>--threads=#</b></dt> 
<dd>Use <b>#</b> threads for compression. When <b>0</b>, or none provided: automatically determined from nb of detected cores.</dd> 
<dt><b>--favor-decSpeed</b></dt> 
<dd>Generate compressed data optimized for decompression speed. Compressed data will be larger as a consequence (typically by ~0.5%), while decompression speed will be improved by 5-20%, depending on use cases. This option only works in combination with very high compression levels (&gt;=10).</dd> 
<dt><b>-D dictionaryName</b></dt> 
<dd>Compress, decompress or benchmark using dictionary <i>dictionaryName</i>. Compression and decompression must use the same dictionary to be compatible. Using a different dictionary during decompression will either abort due to decompression error, or generate a checksum error.</dd> 
<dt><b>-f</b> <b>--[no-]force</b></dt> 
<dd>This option has several effects:</dd>
<dd>If the target file already exists, overwrite it without prompting.</dd> 
 
<dd>When used with <b>--decompress</b> and <b>lz4</b> cannot recognize the type of the source file, copy the source file as is to standard output. This allows <b>lz4cat --force</b> to be used like <b>cat (1)</b> for files that have not been compressed with <b>lz4</b>.</dd></dl>
<dl> 
<dt><b>-c</b> <b>--stdout</b> <b>--to-stdout</b></dt> 
<dd>Force write to standard output, even if it is the console.</dd> 
<dt><b>-m</b> <b>--multiple</b></dt> 
<dd>Multiple input files. Compressed file names will be appended a <b>.lz4</b> suffix. This mode also reduces notification level. Can also be used to list multiple files. <b>lz4 -m</b> has a behavior equivalent to <b>gzip -k</b> (it preserves source files by default).</dd> 
<dt><b>-r</b></dt> 
<dd>operate recursively on directories. This mode also sets <b>-m</b> (multiple input files).</dd> 
<dt><b>-B#</b></dt> 
<dd>Block size [4-7](default : 7) <br/> <b>-B4</b>= 64KB ; <b>-B5</b>= 256KB ; <b>-B6</b>= 1MB ; <b>-B7</b>= 4MB</dd> 
<dt><b>-BI</b></dt> 
<dd>Produce independent blocks (default)</dd> 
<dt><b>-BD</b></dt> 
<dd>Blocks depend on predecessors (improves compression ratio, more noticeable on small blocks)</dd> 
<dt><b>-BX</b></dt> 
<dd>Generate block checksums (default:disabled)</dd> 
<dt><b>--[no-]frame-crc</b></dt> 
<dd>Select frame checksum (default:enabled)</dd> 
<dt><b>--no-crc</b></dt> 
<dd>Disable both frame and block checksums</dd> 
<dt><b>--[no-]content-size</b></dt> 
<dd>Header includes original size (default:not present) <br/> Note : this option can only be activated when the original size can be determined, hence for a file. It won´t work with unknown source size, such as stdin or pipe.</dd> 
<dt><b>--[no-]sparse</b></dt> 
<dd>Sparse mode support (default:enabled on file, disabled on stdout)</dd> 
<dt><b>-l</b></dt> 
<dd>Use Legacy format (typically for Linux Kernel compression) <br/> Note : <b>-l</b> is not compatible with <b>-m</b> (<b>--multiple</b>) nor <b>-r</b></dd>
</dl> <h3>Other options</h3>
<dl> 
<dt><b>-v</b> <b>--verbose</b></dt> 
<dd>Verbose mode</dd> 
<dt><b>-q</b> <b>--quiet</b></dt> 
<dd>Suppress warnings and real-time statistics; specify twice to suppress errors too</dd> 
<dt><b>-h</b> <b>-H</b> <b>--help</b></dt> 
<dd>Display help/long help and exit</dd> 
<dt><b>-V</b> <b>--version</b></dt> 
<dd>Display Version number and exit</dd> 
<dt><b>-k</b> <b>--keep</b></dt> 
<dd>Preserve source files (default behavior)</dd> 
<dt><b>--rm</b></dt> 
<dd>Delete source files on successful compression or decompression</dd> 
<dt><b>--</b></dt> 
<dd>Treat all subsequent arguments as files</dd>
</dl> <h3>Benchmark mode</h3>
<dl> 
<dt><b>-b#</b></dt> 
<dd>Benchmark file(s), using # compression level</dd> 
<dt><b>-e#</b></dt> 
<dd>Benchmark multiple compression levels, from b# to e# (included)</dd> 
<dt><b>-i#</b></dt> 
<dd>Minimum evaluation time in seconds [1-9] (default : 3)</dd>
</dl> <h3>Environment Variables</h3>
<p>It´s possible to pass some parameters to <b>lz4</b> via environment variables. This can be useful in situations where <b>lz4</b> is known to be invoked (from a script for example) but there is no way to pass <b>lz4</b> parameters to influence the compression session. The environment variable has higher priority than executable default, but lower priority than corresponding runtime command. When set as global environment variables, it can be a way to enforce personalized defaults different from the executable set ones.</p>
<dl> 
<dt><b>LZ4_CLEVEL</b></dt> 
<dd>specify a default compression level that <b>lz4</b> employs for compression when no other compression level is specified on command line. Executable default is generally <b>1</b>.</dd> 
<dt><b>LZ4_NBWORKERS</b></dt> 
<dd>specify a default number of threads that <b>lz4</b> will employ for compression. Executable default is generally <b>0</b>, which means auto-determined based on local cpu. This functionality is only relevant when <b>lz4</b> is compiled with multithreading support. The maximum number of workers is capped at <b>LZ4_NBWORKERS_MAX</b> (<b>200</b> by default).</dd>
</dl> <h2>BUGS</h2>
<p>Report bugs at: https://github.com/lz4/lz4/issues</p> <h2>AUTHOR</h2>
<p>Yann Collet</p>
