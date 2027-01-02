---
title: "lzip.lunzip(1)"
name: "lzip-lunzip"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lzip-lunzip/"
description: "lunzip – decompressor for the lzip format"
---

<p>lunzip – decompressor for the lzip format</p> <h2>SYNOPSIS</h2>
<pre><code>lunzip [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>Lunzip is a decompressor for the lzip format written in C. Its small size makes it well suited for embedded devices or software installers that need to decompress files but don't need compression capabilities.</p>
<p>Lzip is a lossless data compressor with a user interface similar to the one of gzip or bzip2. Lzip uses a simplified form of LZMA (Lempel-Ziv-Markov chain-Algorithm) and is designed to achieve complete interoperability between implementations. The maximum dictionary size is 512 MiB so that any lzip file can be decompressed on 32-bit machines. Lzip provides accurate and robust 3-factor integrity checking. 'lzip <b>-0</b>' compresses about as fast as gzip, while 'lzip <b>-9</b>' compresses most files more than bzip2. Decompression speed is intermediate between gzip and bzip2. Lzip provides better data recovery capabilities than gzip and bzip2. Lzip has been designed, written, and tested with great care to replace gzip and bzip2 as general-purpose compressed format for Unix-like systems.</p>
<p>Lunzip provides a 'low memory' mode able to decompress any file using as little memory as 50 kB, irrespective of the dictionary size used to compress the file. To activate it, specify the size of the output buffer with the option <b>--buffer-size</b> and lunzip will use the decompressed file as dictionary for distances beyond the buffer size. Of course, the larger the difference between the buffer size and the dictionary size, the more accesses to disc are needed and the slower the decompression is. This 'low memory' mode only works when decompressing to a regular file and is intended for systems without enough memory (RAM + swap) to keep the whole dictionary at once.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>display usage help and exit</dd> 
<dt><b>--help</b></dt> 
<dd>display full help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-a</b>, <b>--trailing-error</b></dt> 
<dd>exit with error status if trailing data</dd> 
<dt><b>-c</b>, <b>--stdout</b></dt> 
<dd>write to standard output, keep input files</dd> 
<dt><b>-d</b>, <b>--decompress</b></dt> 
<dd>decompress (this is the default)</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>overwrite existing output files</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>keep (don't delete) input files</dd> 
<dt><b>-l</b>, <b>--list</b></dt> 
<dd>print (un)compressed file sizes</dd> 
<dt><b>-o</b>, <b>--output=</b>&lt;file&gt;</dt> 
<dd>write to &lt;file&gt;, keep input files</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress all messages</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>test compressed file integrity</dd> 
<dt><b>-u</b>, <b>--buffer-size=</b>&lt;bytes&gt;</dt> 
<dd>set output buffer size in bytes</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose (a 2nd <b>-v</b> gives more)</dd> 
<dt><b>--loose-trailing</b></dt> 
<dd>allow trailing data seeming corrupt header</dd>
</dl>
<p>If no file names are given, or if a file is '-', lunzip decompresses from standard input to standard output. Numbers may contain underscore separators between groups of digits and may be followed by a SI or binary multiplier: 1_234_567kB, 4KiB. Buffer sizes 12 to 29 are interpreted as powers of two, meaning 2^12 to 2^29 bytes.</p>
<p>To extract all the files from archive 'foo.tar.lz', use the commands 'tar <b>-xf</b> foo.tar.lz' or 'lunzip <b>-cd</b> foo.tar.lz | tar <b>-xf</b> -'.</p>
<p>The ideas embodied in lunzip are due to (at least) the following people: Abraham Lempel and Jacob Ziv (for the LZ algorithm), Andrei Markov (for the definition of Markov chains), G.N.N. Martin (for the definition of range encoding), Igor Pavlov (for putting all the above together in LZMA), and Julian Seward (for bzip2's CLI).</p> <h2>EXIT STATUS</h2>
<p>0 for a normal exit, 1 for environmental problems (file not found, invalid command-line options, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (e.g., bug) which caused lunzip to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to lzip-bug@nongnu.org <br/> Lunzip home page: http://www.nongnu.org/lzip/lunzip.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
