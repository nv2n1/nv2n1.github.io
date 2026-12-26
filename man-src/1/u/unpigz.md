---

title: "unpigz(1)"
name: "unpigz"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unpigz/"
description: "pigz, unpigz – compress or expand files"
---

<p>pigz, unpigz – compress or expand files</p> <h2>SYNOPSIS</h2>
<pre><code>pigz [ -cdfhikKlLmMnNqrRtz0..9,11 ] [ -b
    blocksize ] [ -p threads ] [ -S suffix ]
    [ name ... ]
  
  unpigz [ -cfhikKlLmMnNqrRtz ] [ -b blocksize ] [
    -p threads ] [ -S suffix ] [ name ...
  ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Pigz</i> compresses using threads to make use of multiple processors and cores. The input is broken up into 128 KB chunks with each compressed in parallel. The individual check value for each chunk is also calculated in parallel. The compressed data is written in order to the output, and a combined check value is calculated from the individual check values.</p>
<p>The compressed data format generated is in the gzip, zlib, or single-entry zip format using the deflate compression method. The compression produces partial raw deflate streams which are concatenated by a single write thread and wrapped with the appropriate header and trailer, where the trailer contains the combined check value.</p>
<p>Each partial raw deflate stream is terminated by an empty stored block (using the Z_SYNC_FLUSH option of zlib), in order to end that partial bit stream at a byte boundary. That allows the partial streams to be concatenated simply as sequences of bytes. This adds a very small four to five byte overhead to the output for each input chunk.</p>
<p>The default input block size is 128K, but can be changed with the <b>-b</b> option. The number of compress threads is set by default to the number of online processors, which can be changed using the <b>-p</b> option. Specifying <b>-p 1</b> avoids the use of threads entirely.</p>
<p>The input blocks, while compressed independently, have the last 32K of the previous block loaded as a preset dictionary to preserve the compression effectiveness of deflating in a single thread. This can be turned off using the <b>-i</b> or <b>--independent</b> option, so that the blocks can be decompressed independently for partial error recovery or for random access. This also inserts an extra empty block to flag independent blocks by prefacing each with the nine-byte sequence (in hex): 00 00 FF FF 00 00 00 FF FF.</p>
<p>Decompression can't be parallelized, at least not without specially prepared deflate streams for that purpose. As a result, <i>pigz</i> uses a single thread (the main thread) for decompression, but will create three other threads for reading, writing, and check calculation, which can speed up decompression under some circumstances. Parallel decompression can be turned off by specifying one process ( <b>-dp 1</b> or <b>-tp 1</b> ).</p>
<p>All options on the command line are processed before any names are processed. If no names are provided on the command line, or if &quot;-&quot; is given as a name (but not after &quot;--&quot;), then the input is taken from stdin. If the GZIP or PIGZ environment variables are set, then options are taken from their values before any command line options are processed, first from GZIP, then from PIGZ.</p>
<p>Compressed files can be restored to their original form using <i>pigz -d</i> or <i>unpigz.</i></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-# --fast --best</b></dt> 
<dd>Regulate the speed of compression using the specified digit <i>#</i>, where <b>-1</b> or <b>--fast</b> indicates the fastest compression method (less compression) and <b>-9</b> or <b>--best</b> indicates the slowest compression method (best compression). <b>-0</b> is no compression. <b>-11</b> gives a few percent better compression at a severe cost in execution time, using the zopfli algorithm by Jyrki Alakuijala. The default is <b>-6.</b></dd> 
<dt><b>-A --alias xxx</b></dt> 
<dd>Use xxx as the name for any --zip entry from stdin (the default name is &quot;-&quot;).</dd> 
<dt><b>-b --blocksize mmm</b></dt> 
<dd>Set compression block size to mmmK (default 128KiB).</dd> 
<dt><b>-c --stdout --to-stdout</b></dt> 
<dd>Write all processed output to stdout (won't delete).</dd> 
<dt><b>-C --comment ccc</b></dt> 
<dd>Include the provided comment in the gzip header or zip central file header.</dd> 
<dt><b>-d --decompress --uncompress</b></dt> 
<dd>Decompress the compressed input.</dd> 
<dt><b>-f --force</b></dt> 
<dd>Force overwrite, compress .gz, links, and to terminal.</dd> 
<dt><b>-h --help</b></dt> 
<dd>Display a help screen and quit.</dd> 
<dt><b>-H --huffman</b></dt> 
<dd>Compress using the Huffman-only strategy.</dd> 
<dt><b>-i --independent</b></dt> 
<dd>Compress blocks independently for damage recovery.</dd> 
<dt><b>-k --keep</b></dt> 
<dd>Do not delete original file after processing.</dd> 
<dt><b>-K --zip</b></dt> 
<dd>Compress to PKWare zip (.zip) single entry format.</dd> 
<dt><b>-l --list</b></dt> 
<dd>List the contents of the compressed input.</dd> 
<dt><b>-L --license</b></dt> 
<dd>Display the <i>pigz</i> license and quit.</dd> 
<dt><b>-m --no-time</b></dt> 
<dd>Do not store or restore the modification time. -Nm will store or restore the name, but not the modification time. Note that the order of the options is important.</dd> 
<dt><b>-M --time</b></dt> 
<dd>Store or restore the modification time. -nM will store or restore the modification time, but not the name. Note that the order of the options is important. Modification times are stored only for regular files, not pipes.</dd> 
<dt><b>-n --no-name</b></dt> 
<dd>Do not store or restore the file name or the modification time. This is the default when decompressing. When the file name is not restored from the header, the name of the compressed file with the suffix stripped is the name of the decompressed file. When the modification time is not restored from the header, the modification time of the compressed file is used (not the current time).</dd> 
<dt><b>-N --name</b></dt> 
<dd>Store or restore both the file name and the modification time. This is the default when compressing.</dd> 
<dt><b>-p --processes n</b></dt> 
<dd>Allow up to n processes (default is the number of online processors)</dd> 
<dt><b>-q --quiet --silent</b></dt> 
<dd>Print no messages, even on error.</dd> 
<dt><b>-r --recursive</b></dt> 
<dd>Process the contents of all subdirectories.</dd> 
<dt><b>-R --rsyncable</b></dt> 
<dd>Input-determined block locations for rsync.</dd> 
<dt><b>-S --suffix .sss</b></dt> 
<dd>Use suffix .sss instead of .gz (for compression).</dd> 
<dt><b>-t --test</b></dt> 
<dd>Test the integrity of the compressed input.</dd> 
<dt><b>-U --rle</b></dt> 
<dd>Compress using the run length encoding strategy.</dd> 
<dt><b>-v --verbose</b></dt> 
<dd>Provide more verbose output.</dd> 
<dt><b>-V --version</b></dt> 
<dd>Show the version of pigz. -vV also shows the zlib version.</dd> 
<dt><b>-z --zlib</b></dt> 
<dd>Compress to zlib (.zz) instead of gzip format.</dd> 
<dt><b>--</b></dt> 
<dd>All arguments after &quot;--&quot; are treated as file names (for names that start with &quot;-&quot;)</dd> 
<dt>These options are unique to the -11 compression level:</dt> 
 
<dt><b>-F --first</b></dt> 
<dd>Do iterations first, before block split (default is last).</dd> 
<dt><b>-I, --iterations n</b></dt> 
<dd>Number of iterations for optimization (default 15).</dd> 
<dt><b>-J, --maxsplits n</b></dt> 
<dd>Maximum number of split blocks (default 15).</dd> 
<dt><b>-O --oneblock</b></dt> 
<dd>Do not split into smaller blocks (default is block splitting).</dd>
</dl> <h2>COPYRIGHT NOTICE</h2>
<p>This software is provided 'as-is', without any express or implied warranty. In no event will the author be held liable for any damages arising from the use of this software.</p>
<p>Copyright (C) 2007-2023 Mark Adler &lt;madler@alumni.caltech.edu&gt;</p>
