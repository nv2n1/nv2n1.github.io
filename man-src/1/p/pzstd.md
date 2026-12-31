---

title: "pzstd(1)"
name: "pzstd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pzstd/"
description: "PZSTD – parallelized Zstandard compression, a la pigz"
---

<p>PZSTD – parallelized Zstandard compression, a la pigz</p> <h2>DESCRIPTION</h2> <h3>Usage:</h3>
<dl> 
 
<dd>pzstd [args] [FILE(s)]</dd>
</dl> <h3>Parallel ZSTD options:</h3>
<dl> 
<dt><b>-p</b>, <b>--processes</b></dt> 
<dd># : number of threads to use for (de)compression (default:&lt;numcpus&gt;)</dd>
</dl> <h3>ZSTD options:</h3>
<dl> 
<dt>-#</dt> 
<dd>: # compression level (1-19, default:&lt;numcpus&gt;)</dd> 
<dt><b>-d</b>, <b>--decompress</b></dt> 
<dd>: decompression</dd> 
<dt><b>-o</b></dt> 
<dd>file : result stored into `file` (only if 1 input file)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>: overwrite output without prompting, (de)compress links</dd> 
<dt><b>--rm</b></dt> 
<dd>: remove source file(s) after successful (de)compression</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>: preserve source file(s) (default)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>: display help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>: display version number and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>: verbose mode; specify multiple times to increase log level (default:2)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>: suppress warnings; specify twice to suppress errors too</dd> 
<dt><b>-c</b>, <b>--stdout</b></dt> 
<dd>: write to standard output (even if it is the console)</dd> 
<dt><b>-r</b></dt> 
<dd>: operate recursively on directories</dd> 
<dt><b>--ultra</b></dt> 
<dd>: enable levels beyond 19, up to 22 (requires more memory)</dd> 
<dt><b>-C</b>, <b>--check</b></dt> 
<dd>: integrity check (default)</dd> 
<dt><b>--no-check</b></dt> 
<dd>: no integrity check</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>: test compressed file integrity</dd> 
<dt><b>--</b></dt> 
<dd>: all arguments after &quot;--&quot; are treated as files</dd>
</dl>
