---

title: "p7zip(1)"
name: "p7zip"
section: "1"
letter: "p"
url: "/docs/linux/man/1-p7zip/"
description: "p7zip – Wrapper on 7-Zip file archiver with high compression ratio"
---

<p>p7zip – Wrapper on 7-Zip file archiver with high compression ratio</p> <h2>SYNOPSIS</h2>
<pre><code>p7zip [-c|--stdout|--to-stdout] [-d|--decompress|--uncompress] [-f|--force] [-h|--help] [-k|--keep] [--] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>7-Zip is a file archiver supporting 7z (that implements LZMA compression algorithm featuring very high compression ratio), LZMA2, XZ, ZIP, Zip64, CAB, RAR (if the non-free p7zip-rar package is installed), ARJ, GZIP, BZIP2, TAR, CPIO, RPM, ISO, most filesystem images and DEB formats. Compression ratio in the new 7z format is 30-50% better than ratio in ZIP format.</p>
<p><b>p7zip</b> is a gzip-like CLI wrapper script for 7-Zip, and handles only the 7z format (the native format of 7-Zip), internally executing either <b>7za</b>(1) or <b>7zr</b>(1) command.</p>
<p>With no switches passed in the command line, each given <i>file</i> argument is compressed into <i>file.7z</i>, and then removed.</p>
<p>With the <b>-d</b> switch each passed <i>file</i> needs to end with the <i>.7z</i> extension and is decompressed. After the decompression the original <i>file</i> is removed unless it contained more than one archived file.</p>
<p>When used without any <i>file</i> argument, <b>p7zip</b> reads data from the standard input and compresses (or decompresses in case of <b>-d</b>) it into the standard output.</p> <h2>SWITCHES</h2>
<dl> 
<dt><b>-c</b>, <b>--stdout</b>, <b>--to-stdout</b></dt> 
<dd>Write output on standard output.</dd> 
<dt><b>-d</b>, <b>--decompress</b>, <b>--uncompress</b></dt> 
<dd>Decompress file.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Skip some checks and force compression or decompression.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage.</dd> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>Do not delete input file.</dd> 
<dt><b>--</b></dt> 
<dd>Treat all subsequent arguments as file names, even if they start with a dash.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>7z</b>(1), <b>7za</b>(1), <b>7zr</b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-zip/">zip</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Written for Debian by Mohammed Adnene Trojette. Updated by Robert Luberda.</p>
