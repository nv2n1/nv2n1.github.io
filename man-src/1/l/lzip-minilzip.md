---
title: "lzip.minilzip(1)"
name: "lzip-minilzip"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lzip-minilzip/"
description: "minilzip – reduces the size of files"
---

<p>minilzip – reduces the size of files</p> <h2>SYNOPSIS</h2>
<pre><code>minilzip [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>Minilzip is a test program for the compression library lzlib. Minilzip is not intended to be installed because lzip has more features, but minilzip is well tested and you can use it as your main compressor if so you wish.</p>
<p>Lzip is a lossless data compressor with a user interface similar to the one of gzip or bzip2. Lzip uses a simplified form of LZMA (Lempel-Ziv-Markov chain-Algorithm) and is designed to achieve complete interoperability between implementations. The maximum dictionary size is 512 MiB so that any lzip file can be decompressed on 32-bit machines. Lzip provides accurate and robust 3-factor integrity checking. 'lzip <b>-0</b>' compresses about as fast as gzip, while 'lzip <b>-9</b>' compresses most files more than bzip2. Decompression speed is intermediate between gzip and bzip2. Lzip provides better data recovery capabilities than gzip and bzip2. Lzip has been designed, written, and tested with great care to replace gzip and bzip2 as general-purpose compressed format for Unix-like systems.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>display usage help and exit</dd> 
<dt><b>--help</b></dt> 
<dd>display full help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-a</b>, <b>--trailing-error</b></dt> 
<dd>exit with error status if trailing data</dd> 
<dt><b>-b</b>, <b>--member-size=</b>&lt;bytes&gt;</dt> 
<dd>set member size limit of multimember files</dd> 
<dt><b>-c</b>, <b>--stdout</b></dt> 
<dd>write to standard output, keep input files</dd> 
<dt><b>-d</b>, <b>--decompress</b></dt> 
<dd>decompress, test compressed file integrity</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>overwrite existing output files</dd> 
<dt><b>-F</b>, <b>--recompress</b></dt> 
<dd>force re-compression of compressed files</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>keep (don't delete) input files</dd> 
<dt><b>-m</b>, <b>--match-length=</b>&lt;bytes&gt;</dt> 
<dd>set match length limit in bytes [36]</dd> 
<dt><b>-o</b>, <b>--output=</b>&lt;file&gt;</dt> 
<dd>write to &lt;file&gt;, keep input files</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress all messages</dd> 
<dt><b>-s</b>, <b>--dictionary-size=</b>&lt;bytes&gt;</dt> 
<dd>set dictionary size limit in bytes [8 MiB]</dd> 
<dt><b>-S</b>, <b>--volume-size=</b>&lt;bytes&gt;</dt> 
<dd>set volume size limit in bytes</dd> 
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>test compressed file integrity</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose (a 2nd <b>-v</b> gives more)</dd> 
<dt><b>-0</b> .. <b>-9</b></dt> 
<dd>set compression level [default 6]</dd> 
<dt><b>--loose-trailing</b></dt> 
<dd>allow trailing data seeming corrupt header</dd> 
<dt><b>--check-lib</b></dt> 
<dd>compare version of lzlib.h with liblz.{a,so}</dd>
</dl>
<p>If no file names are given, or if a file is '-', minilzip compresses or decompresses from standard input to standard output. Numbers may contain underscore separators between groups of digits and may be followed by a SI or binary multiplier: 1_234_567kB, 4KiB. Dictionary sizes 12 to 29 are interpreted as powers of two, meaning 2^12 to 2^29 bytes.</p>
<p>The bidimensional parameter space of LZMA can't be mapped to a linear scale optimal for all files. If your files are large, very repetitive, etc, you may need to use the options <b>--dictionary-size</b> and <b>--match-length</b> directly to achieve optimal performance.</p>
<p>To extract all the files from archive 'foo.tar.lz', use the commands 'tar <b>-xf</b> foo.tar.lz' or 'minilzip <b>-cd</b> foo.tar.lz | tar <b>-xf</b> -'.</p>
<p>The ideas embodied in lzlib are due to (at least) the following people: Abraham Lempel and Jacob Ziv (for the LZ algorithm), Andrei Markov (for the definition of Markov chains), G.N.N. Martin (for the definition of range encoding), Igor Pavlov (for putting all the above together in LZMA), and Julian Seward (for bzip2's CLI).</p> <h2>EXIT STATUS</h2>
<p>0 for a normal exit, 1 for environmental problems (file not found, invalid command-line options, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (e.g., bug) which caused minilzip to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to lzip-bug@nongnu.org <br/> Lzlib home page: http://www.nongnu.org/lzip/lzlib.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Antonio Diaz Diaz. License GPLv2+: GNU GPL version 2 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law. Using lzlib 1.16 Using LZ_API_VERSION = 1016</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>minilzip</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>minilzip</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lzlib</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
