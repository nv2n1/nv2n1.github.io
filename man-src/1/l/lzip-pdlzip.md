---
title: "lzip.pdlzip(1)"
name: "lzip-pdlzip"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lzip-pdlzip/"
description: "pdlzip – reduces the size of files"
---

<p>pdlzip – reduces the size of files</p> <h2>SYNOPSIS</h2>
<pre><code>pdlzip [options] [files]</code></pre><h2>DESCRIPTION</h2>
<p>Pdlzip is a permissively licensed implementation of the lzip data compressor, intended for those who can't distribute (or even use) GPL licensed Free Software. The name of pdlzip comes from 'public domain lzip'. Pdlzip is written in C.</p>
<p>Lzip is a lossless data compressor with a user interface similar to the one of gzip or bzip2. Lzip uses a simplified form of LZMA (Lempel-Ziv-Markov chain-Algorithm) and is designed to achieve complete interoperability between implementations. The maximum dictionary size is 512 MiB so that any lzip file can be decompressed on 32-bit machines. Lzip provides accurate and robust 3-factor integrity checking. 'lzip <b>-0</b>' compresses about as fast as gzip, while 'lzip <b>-9</b>' compresses most files more than bzip2. Decompression speed is intermediate between gzip and bzip2. Lzip provides better data recovery capabilities than gzip and bzip2. Lzip has been designed, written, and tested with great care to replace gzip and bzip2 as general-purpose compressed format for Unix-like systems.</p>
<p>Pdlzip is also able to decompress legacy lzma-alone (.lzma) files. Lzma-alone is a very bad format; it is essentially a raw LZMA stream. If you keep any lzma-alone files, it is advisable to recompress them to lzip format. Lziprecover can convert some lzma-alone files to lzip format without recompressing.</p> <h2>OPTIONS</h2>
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
<dt><b>-t</b>, <b>--test</b></dt> 
<dd>test compressed file integrity</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose (a 2nd <b>-v</b> gives more)</dd> 
<dt><b>-0</b> .. <b>-9</b></dt> 
<dd>set compression level [default 6]</dd> 
<dt><b>--loose-trailing</b></dt> 
<dd>allow trailing data seeming corrupt header</dd>
</dl>
<p>If no file names are given, or if a file is '-', pdlzip compresses or decompresses from standard input to standard output. Numbers may contain underscore separators between groups of digits and may be followed by a SI or binary multiplier: 1_234_567kB, 4KiB. Dictionary sizes 12 to 27 are interpreted as powers of two, meaning 2^12 to 2^27 bytes.</p>
<p>The bidimensional parameter space of LZMA can't be mapped to a linear scale optimal for all files. If your files are large, very repetitive, etc, you may need to use the options <b>--dictionary-size</b> and <b>--match-length</b> directly to achieve optimal performance. For example, <b>-9m64</b> usually compresses executables more (and faster) than <b>-9</b>.</p>
<p>To extract all the files from archive 'foo.tar.lz', use the commands 'tar <b>-xf</b> foo.tar.lz' or 'pdlzip <b>-cd</b> foo.tar.lz | tar <b>-xf</b> -'.</p>
<p>Pdlzip includes public domain compression/decompression code from the LZMA SDK (Software Development Kit) written by Igor Pavlov.</p> <h2>EXIT STATUS</h2>
<p>0 for a normal exit, 1 for environmental problems (file not found, invalid command-line options, I/O errors, etc), 2 to indicate a corrupt or invalid input file, 3 for an internal consistency error (e.g., bug) which caused pdlzip to panic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to lzip-bug@nongnu.org <br/> Pdlzip home page: http://www.nongnu.org/lzip/pdlzip.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Antonio Diaz Diaz. Public Domain 2009 Igor Pavlov. License 2-clause BSD. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
