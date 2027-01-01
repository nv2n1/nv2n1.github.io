---
title: "bgzip(1)"
name: "bgzip"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bgzip/"
description: "bgzip – Block compression/decompression utility"
---

<p>bgzip – Block compression/decompression utility</p> <h2>SYNOPSIS</h2>
<pre><code>bgzip [-cdfhikrt] [-b virtualOffset] [-I index_name] [-l compression_level] [-o outfile] [-s size] [-@ threads] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>Bgzip compresses files in a similar manner to, and compatible with, <a href="/docs/linux/man/1-gzip/">gzip</a>(1). The file is compressed into a series of small (less than 64K) 'BGZF' blocks. This allows indexes to be built against the compressed file and used to retrieve portions of the data without having to decompress the entire file.</p>
<p>If no files are specified on the command line, bgzip will compress (or decompress if the -d option is used) standard input to standard output. If a file is specified, it will be compressed (or decompressed with -d). If the -c option is used, the result will be written to standard output, otherwise when compressing bgzip will write to a new file with a .gz suffix and remove the original. When decompressing the input file must have a .gz suffix, which will be removed to make the output name. Again after decompression completes the input file will be removed. When multiple files are given as input, the operation is performed on all of them. Access and modification time of input file from filesystem is set to output file. Note, access time may get updated by system when it deems appropriate.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--binary</b></dt> 
<dd>Bgzip will attempt to ensure BGZF blocks end on a newline when the input is a text file. The exception to this is where a single line is larger than a BGZF block (64Kb). This can aid tools that use the index to perform random access on the compressed stream, as the start of a block is likely to also be the start of a text record. <p>This option processes text files as if they were binary content, ignoring the location of newlines. This also restores the behaviour for text files to bgzip version 1.15 and earlier.</p> </dd> 
<dt><b>-b, --offset </b><i>INT</i></dt> 
<dd>Decompress to standard output from virtual file position (0-based uncompressed offset). Implies -c and -d.</dd> 
<dt><b>-c, --stdout</b></dt> 
<dd>Write to standard output, keep original files unchanged.</dd> 
<dt><b>-d, --decompress</b></dt> 
<dd>Decompress.</dd> 
<dt><b>-f, --force</b></dt> 
<dd>Overwrite files without asking, or decompress files that don't have a known compression filename extension (e.g., <i>.gz</i>) without asking. Use <b>--force</b> twice to do both without asking.</dd> 
<dt><b>-g, --rebgzip</b></dt> 
<dd>Try to use an existing index to create a compressed file with matching block offsets. The index must be specified using the <b>-I</b> <b></b><i>file.gzi</i> option. Note that this assumes that the same compression library and level are in use as when making the original file. Don't use it unless you know what you're doing.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Displays a help message.</dd> 
<dt><b>-i, --index</b></dt> 
<dd>Create a BGZF index while compressing. Unless the -I option is used, this will have the name of the compressed file with .gzi appended to it.</dd> 
<dt><b>-I, --index-name </b><i>FILE</i></dt> 
<dd>Index file name.</dd> 
<dt><b>-k, --keep</b></dt> 
<dd>Do not delete input file during operation.</dd> 
<dt><b>-l, --compress-level </b><i>INT</i></dt> 
<dd>Compression level to use when compressing. From 0 to 9, or -1 for the default level set by the compression library. [-1]</dd> 
<dt><b>-o, --output </b><i>FILE</i></dt> 
<dd>Write to a file, keep original files unchanged, will overwrite an existing file.</dd> 
<dt><b>-r, --reindex</b></dt> 
<dd>Rebuild the index on an existing compressed file.</dd> 
<dt><b>-s, --size </b><i>INT</i></dt> 
<dd>Decompress INT bytes (uncompressed size) to standard output. Implies -c.</dd> 
<dt><b>-t, --test</b></dt> 
<dd>Test the integrity of the compressed file.</dd> 
<dt><b>-@, --threads </b><i>INT</i></dt> 
<dd>Number of threads to use [1].</dd>
</dl> <h2>BGZF FORMAT</h2>
<p>The BGZF format written by bgzip is described in the SAM format specification available from http://samtools.github.io/hts-specs/SAMv1.pdf.</p>
<p>It makes use of a gzip feature which allows compressed files to be concatenated. The input data is divided into blocks which are no larger than 64 kilobytes both before and after compression (including compression headers). Each block is compressed into a gzip file. The gzip header includes an extra sub-field with identifier 'BC' and the length of the compressed block, including all headers.</p>
 <h2>GZI FORMAT</h2>
<p>The index format is a binary file listing pairs of compressed and uncompressed offsets in a BGZF file. Each compressed offset points to the start of a BGZF block. The uncompressed offset is the corresponding location in the uncompressed data stream.</p>
<p>All values are stored as little-endian 64-bit unsigned integers.</p>
<p>The file contents are:</p>

<pre>uint64_t number_entries
</pre><p>followed by number_entries pairs of:</p>

<pre>uint64_t compressed_offset
uint64_t uncompressed_offset
</pre>
 <h2>EXAMPLES</h2><pre># Compress stdin to stdout
bgzip &lt; /usr/share/dict/words &gt; /tmp/words.gz
# Make a .gzi index
bgzip -r /tmp/words.gz
# Extract part of the data using the index
bgzip -b 367635 -s 4 /tmp/words.gz 
# Uncompress the whole file, removing the compressed copy
bgzip -d /tmp/words.gz
</pre>
 <h2>AUTHOR</h2>
<p>The BGZF library was originally implemented by Bob Handsaker and modified by Heng Li for remote file access and in-memory caching.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-gzip/">gzip</a></i>(1), <i><a href="/docs/linux/man/1-tabix/">tabix</a></i>(1)</p>
