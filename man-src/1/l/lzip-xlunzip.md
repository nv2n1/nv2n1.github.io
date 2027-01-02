---
title: "lzip.xlunzip(1)"
name: "lzip-xlunzip"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lzip-xlunzip/"
description: "xlunzip – test tool for the lzip_decompress linux module"
---

<p>xlunzip – test tool for the lzip_decompress linux module</p> <h2>SYNOPSIS</h2>
<pre><code>xlunzip [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>Xlunzip is a test tool for the lzip decompression code of my lzip patch for linux. Xlunzip is similar to lunzip, but it uses the lzip_decompress linux module as a backend. Xlunzip tests the module for stream, buffer-to-buffer, and mixed decompression modes, including in-place decompression (using the same buffer for input and output). You can use xlunzip to check that the module produces correct results when decompressing single member files, multimember files, or the concatenation of two or more compressed files. Xlunzip can be used with unzcrash to test the robustness of the module to the decompression of corrupted data.</p>
<p>The distributed index feature of the lzip format allows xlunzip to decompress concatenated files in place. This can't be guaranteed to work with formats like gzip or bzip2 because they can't detect whether a high compression ratio in the first members of the multimember data is being masked by a low compression ratio in the last members.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-c</b>, <b>--stdout</b></dt> 
<dd>write to standard output, keep input files</dd> 
<dt><b>-d</b>, <b>--decompress</b></dt> 
<dd>decompress (this is the default)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>overwrite existing output files</dd> 
<dt><b>-I</b>, <b>--in-place</b></dt> 
<dd>decompress or test using only one buffer</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>keep (don't delete) input files</dd> 
<dt><b>-o</b>, <b>--output=</b>&lt;file&gt;</dt> 
<dd>write to &lt;file&gt;, keep input files</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress all messages</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>test compressed file integrity</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose (a 2nd <b>-v</b> gives more)</dd>
</dl> <h3>These options are ignored when --in-place is in effect:</h3>
<dl> 
<dt><b>--insize[=</b>&lt;size&gt;]</dt> 
<dd>pre-allocate and fill inbuf [default 16 KiB]</dd> 
<dt><b>--outsize[=</b>&lt;size&gt;]</dt> 
<dd>pre-allocate outbuf [default 512 MiB]</dd> 
<dt><b>--nofill</b></dt> 
<dd>do not pass a fill function; requires <b>--insize</b></dd> 
<dt><b>--noflush</b></dt> 
<dd>do not pass a flush function; requires <b>--outsize</b></dd>
</dl>
<p>If no file names are given, or if a file is '-', xlunzip decompresses from standard input to standard output. Numbers may contain underscore separators between groups of digits and may be followed by a SI or binary multiplier: 1_234_567kB, 4KiB.</p>
<p>To extract all the files from archive 'foo.tar.lz', use the commands 'tar <b>-xf</b> foo.tar.lz' or 'xlunzip <b>-cd</b> foo.tar.lz | tar <b>-xf</b> -'.</p> <h2>EXIT STATUS</h2>
<p>0 for a normal exit, 1 for environmental problems (file not found, invalid command-line options, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (e.g., bug) which caused xlunzip to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to lzip-bug@nongnu.org <br/> Xlunzip home page: http://www.nongnu.org/lzip/xlunzip.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
