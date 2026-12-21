---
title: "uncompress.real(1)"
name: "uncompress-real"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uncompress-real/"
description: "compress, uncompress.real – compress and expand data"
---

<p>compress, uncompress.real – compress and expand data</p> <h2>SYNOPSIS</h2>
<pre><code>compress [ -f ] [ -k ] [ -v ] [
    -c ] [ -V ] [ -r ] [ -b bits ] [
    -- ] [ name ... ]
  
  uncompress.real [ -f ] [ -k ] [ -v ] [ -c ]
    [ -V ] [ -- ] [ name ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Note that the program that would normally be installed as <i>uncompress</i> is installed for Debian as <i>uncompress.real</i>. This has been done to avoid conflicting with the more-commonly-used program with the same name that is part of the gzip package.</p>
<p><i>Compress</i> reduces the size of the named files using adaptive Lempel-Ziv coding. Whenever possible, each file is replaced by one with the extension <b>.Z,</b> while keeping the same ownership modes, access and modification times. If no files are specified, the standard input is compressed to the standard output. <i>Compress</i> will only attempt to compress regular files. In particular, it will ignore symbolic links. If a file has multiple hard links, <i>compress</i> will refuse to compress it unless the <b>-f</b> flag is given.</p>
<p>If <b>-f</b> is not given and <i>compress</i> is run in the foreground, the user is prompted as to whether an existing file should be overwritten.</p>
<p>Compressed files can be restored to their original form using <i>uncompress.real</i>.</p>
<p><i>uncompress.real</i> takes a list of files on its command line and replaces each file whose name ends with <b>.Z</b> and which begins with the correct magic number with an uncompressed file without the <b>.Z.</b> The uncompressed file will have the mode, ownership and timestamps of the compressed file.</p>
<p>The <b>-k</b> option makes <i>compress/uncompress</i> keep the input files instead of automatically removing them.</p>
<p>The <b>-c</b> option makes <i>compress/uncompress.real</i> write to the standard output; no files are changed.</p>
<p>If the <b>-r</b> flag is specified, <i>compress</i> will operate recursively. If any of the file names specified on the command line are directories, <i>compress</i> will descend into the directory and compress all the files it finds there. When compressing, any files already compressed will be ignored, and when decompressing, any files already decompressed will be ignored.</p>
<p>The <b>-V</b> flag tells each of these programs to print its version and patchlevel, along with any preprocessor flags specified during compilation, on stderr before doing any compression or uncompression.</p>
<p><i>Compress</i> uses the modified Lempel-Ziv algorithm popularized in &quot;A Technique for High Performance Data Compression&quot;, Terry A. Welch, <i>IEEE Computer,</i> vol. 17, no. 6 (June 1984), pp. 8–19. Common substrings in the file are first replaced by 9-bit codes 257 and up. When code 512 is reached, the algorithm switches to 10-bit codes and continues to use more bits until the limit specified by the <b>-b</b> flag is reached (default 16). <i>Bits</i> must be between 9 and 16. The default can be changed in the source to allow <i>compress</i> to be run on a smaller machine.</p>
<p>After the <i>bits</i> limit is attained, <i>compress</i> periodically checks the compression ratio. If it is increasing, <i>compress</i> continues to use the existing code dictionary. However, if the compression ratio decreases, <i>compress</i> discards the table of substrings and rebuilds it from scratch. This allows the algorithm to adapt to the next &quot;block&quot; of the file.</p>
<p>Note that the <b>-b</b> flag is omitted for <i>uncompress.real</i>, since the <i>bits</i> parameter specified during compression is encoded within the output, along with a magic number to ensure that neither decompression of random data nor recompression of compressed data is attempted.</p>
<p>The amount of compression obtained depends on the size of the input, the number of <i>bits</i> per code, and the distribution of common substrings. Typically, text such as source code or English is reduced by 50–60%. Compression is generally much better than that achieved by Huffman coding (as used in <i>pack</i>), or adaptive Huffman coding (<i>compact</i>), and takes less time to compute.</p>
<p>Under the <b>-v</b> option, a message is printed yielding the percentage of reduction for each file compressed.</p>
<p><b>--</b> may be used to halt option parsing and force all remaining arguments to be treated as paths.</p> <h2>DIAGNOSTICS</h2>
<p>Exit status is normally 0; if the last file is larger after (attempted) compression, the status is 2; if an error occurs, exit status is 1.</p>
<p>Usage: compress [-dfvcVr] [-b maxbits] [file ...] <br/> Invalid options were specified on the command line. <br/> Missing maxbits <br/> Maxbits must follow <b>-b</b>. <br/> <i>file</i>: not in compressed format <br/> The file specified to <i>uncompress.real</i> has not been compressed. <br/> <i>file</i>: compressed with <i>xx</i> bits, can only handle <i>yy</i> bits <br/> <i>File</i> was compressed by a program that could deal with more <i>bits</i> than the compress code on this machine. Recompress the file with smaller <i>bits</i>. <br/> <i>file</i>: already has .Z suffix -- no change <br/> The file is assumed to be already compressed. Rename the file and try again. <br/> <i>file</i>: filename too long to tack on .Z <br/> The file cannot be compressed because its name is longer than 12 characters. Rename and try again. This message does not occur on BSD systems. <br/> <i>file</i> already exists; do you wish to overwrite (y or n)? <br/> Respond &quot;y&quot; if you want the output file to be replaced; &quot;n&quot; if not. <br/> uncompress.real: corrupt input <br/> A SIGSEGV violation was detected which usually means that the input file has been corrupted. <br/> Compression: <i>xx.xx%</i> <br/> Percentage of the input saved by compression. (Relevant only for <b>-v</b>.) <br/> -- not a regular file or directory: ignored <br/> When the input file is not a regular file or directory, (e.g. a symbolic link, socket, FIFO, device file), it is left unaltered. <br/> -- has <i>xx</i> other links: unchanged <br/> The input file has links; it is left unchanged. See <i><a href="/docs/linux/man/1-ln/">ln</a></i>(1) for more information. Use the <b>-f</b> flag to force compression of multiply-linked files. <br/> -- file unchanged <br/> No savings is achieved by compression. The input remains virgin. <br/>
</p> <h2>BUGS</h2>
<p>Although compressed files are compatible between machines with large memory, <b>-b</b>12 should be used for file transfer to architectures with a small process data space (64 KiB or less, as exhibited by the DEC PDP series, the Intel 80286, etc.)</p> <h2>SEE ALSO</h2>
<p><b>pack</b>(1), <b>compact</b>(1)</p>
