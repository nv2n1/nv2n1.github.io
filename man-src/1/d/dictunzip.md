---
title: "dictunzip(1)"
name: "dictunzip"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dictunzip/"
description: "dictzip, dictunzip – compress (or expand) files, allowing random access"
---

<p>dictzip, dictunzip – compress (or expand) files, allowing random access</p> <h2>SYNOPSIS</h2>
<pre><code>dictzip [options] name
dictunzip [options] name</code></pre><h2>DESCRIPTION</h2>
<p><b>dictzip</b> compresses files using the <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1) algorithm (LZ77) in a manner which is completely compatible with the <b>gzip</b> file format. An extension to the <b>gzip</b> file format (Extra Field, described in 2.3.1.1 of RFC 1952) allows extra data to be stored in the header of a compressed file. Programs like <b>gzip</b> and <b>zcat</b> will ignore this extra data. However, <b>dictd</b>(8), the DICT protocol dictionary server will make use of this data to perform pseudo-random access on the file. Files in the <b>dictzip</b> format should end in &quot;.dz&quot; so that they may be distinguished from common <b>gzip</b> files that do not contain the special header information.</p>
<p>From RFC 1952, the extra field is specified as follows:</p>

<p>If the FLG.FEXTRA bit is set, an &quot;extra field&quot; is present in the header, with total length XLEN bytes. It consists of a series of subfields, each of the form:</p>
<pre>+---+---+---+---+==================================+
|SI1|SI2|  LEN  |... LEN bytes of subfield data ...|
+---+---+---+---+==================================+</pre>
<p>SI1 and SI2 provide a subfield ID, typically two ASCII letters with some mnemonic value. Jean-Loup Gailly &lt;gzip@prep.ai.mit.edu&gt; is maintaining a registry of subfield IDs; please send him any subfield ID you wish to use. Subfield IDs with SI2 = 0 are reserved for future use.</p>
<p>LEN gives the length of the subfield data, excluding the 4 initial bytes.</p> <p>The <b>dictzip</b> program uses 'R' for SI1, and 'A' for SI2 (i.e., &quot;Random Access&quot;). After the LEN field, the data is arranged as follows:</p>

<pre>+---+---+---+---+---+---+===============================+
|  VER  | CHLEN | CHCNT |  ... CHCNT words of data ...  |
+---+---+---+---+---+---+===============================+</pre>
<p>As per RFC 1952, all data is stored least-significant byte first. For VER 1 of the data, all values are 16-bits long (2 bytes), and are unsigned integers.</p>
<p>XLEN (which is specified earlier in the header) is a two byte integer, so the extra field can be 0xffff bytes long, 2 bytes of which are used for the subfield ID (SI1 and SI1), and 2 bytes of which are used for the subfield length (LEN). This leaves 0xfffb bytes (0x7ffd 2-byte entries or 0x3ffe 4-byte entries). Given that the zip output buffer must be 10% + 12 bytes larger than the input buffer, we can store 58969 bytes per entry, or about 1.8GB if the 2-byte entries are used. If this becomes a limiting factor, another format version can be selected and defined for 4-byte entries.</p>
<p>For compression, the file is divided up into &quot;chunks&quot; of data, each chunk is less than 64kB, and can be compressed into an area that is also less than 64kB long (taking incompressible data into account -- usually the data is compressed into a block that is much smaller than the original). The CHLEN field specifies the length of a &quot;chunk&quot; of data. The CHCNT field specifies how many chunks are preset, and the CHCNT words of data specifies how long each chunk is after compression (i.e., in the current compressed file).</p>
<p>To perform random access on the data, the offset and length of the data are provided to library routines. These routines determine the chunk in which the desired data begins, and decompresses that chunk. Consecutive chunks are decompressed as necessary.</p> <h2>TRADEOFFS</h2>
<dl> 
<dt><b>Speed</b></dt> 
<dd>True random file access is not realized, since any access, even for a single byte, requires that a 64kB chunk be read and decompressed. This is slower than accessing a flat text file, but is much, much faster than performing serial access on a fully compressed file.</dd> 
<dt><b>Space</b></dt> 
<dd>For the textual dictionary databases we are working with, the use of 64kB chunks and maximal LZ77 compression realizes a file which is only about 4% larger than the same file compressed all at once.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> or <b>--decompress</b></dt> 
<dd>Decompress. This is the default if the executable is called <b>dictunzip</b>.</dd> 
<dt><b>-c</b> or <b>--stdout</b></dt> 
<dd>Write output on standard output; keep original files unchanged. This is only available when decompressing (because parts of the header must be updated after a write when compressing).</dd> 
<dt><b>-f</b> or <b>--force</b></dt> 
<dd>Force compression or decompression even if the output file already exists.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-k</b> or <b>--keep</b></dt> 
<dd>Do not delete the original file.</dd> 
<dt><b>-l</b> or <b>--list</b></dt> 
<dd>For each compressed file, list the following fields: <p> <br/> type: dzip, gzip, or text (includes files in unknown formats) <br/> crc: CRC checksum <br/> date and time: from header <br/> chunks: number of chunks in file <br/> size: size of each uncompressed chunk <br/> compr.: compressed size <br/> uncompr.: uncompressed size <br/> ratio: compression ratio (0.0% if unknown) <br/> name: name of uncompressed file</p> <p>Unlike <b>gzip</b>, the compression method is not detected.</p> </dd> 
<dt><b>-L</b> or <b>--license</b></dt> 
<dd>Display the <b>dictzip</b> license and quit.</dd> 
<dt><b>-t</b> or <b>--test</b></dt> 
<dd>Check the compressed file integrity. This option is not implemented. Instead, it will list the header information.</dd> 
<dt><b>-n</b> or <b>--no-name</b></dt> 
<dd>Don't save the original filename and timestamp.</dd> 
<dt><b>-v</b> or <b>--verbose</b></dt> 
<dd>Verbose. Display extra information during compression.</dd> 
<dt><b>-V</b> or <b>--version</b></dt> 
<dd>Version. Display the version number and compilation options then quit.</dd> 
<dt><b>-s</b><i> start or </i><b>--start</b><i> start</i></dt> 
<dd>Specify the offer to start decompression, using decimal numbers. The default is at the beginning of the file.</dd> 
<dt><b>-e</b><i> size or </i><b>--size</b><i> size</i></dt> 
<dd>Specify the size of the portion of the file to decompress, using decimal numbers. The default is the whole file.</dd> 
<dt><b>-S</b><i> start or </i><b>--Start</b><i> start</i></dt> 
<dd>Specify the offer to start decompression, using base64 numbers. The default is at the beginning of the file.</dd> 
<dt><b>-E</b><i> size or </i><b>--Size</b><i> start</i></dt> 
<dd>Specify the size of the portion of the file to decompress, using base64 numbers. The default is the whole file.</dd> 
<dt><b>-p</b><i> prefilter or </i><b>--pre</b><i> prefilter</i></dt> 
<dd>Specify a shell command to execute as a filter before compression or decompression of a chunk. The pre- and post-compression filters can be used to provide additional compression or output formatting. The filters may not increase the buffer size significantly. The pre- and post-compression filters were designed to provide the most general interface possible.</dd> 
<dt><b>-P</b><i> postfilter or </i><b>--post</b><i> postfilter</i></dt> 
<dd>Specify a shell command to execute as a filter after compression or decompression.</dd>
</dl> <h2>CREDITS</h2>
<p><b>dictzip</b> was written by Rik Faith (faith@cs.unc.edu) and is distributed under the terms of the GNU General Public License. If you need to distribute under other terms, write to the author.</p>
<p>The main libraries used by this programs (zlib, regex, libmaa) are distributed under different terms, so you may be able to use the libraries for applications which are incompatible with the GPL -- please see the copyright notices and license information that come with the libraries for more information, and consult with your attorney to resolve these issues.</p> <h2>SEE ALSO</h2>
<p><b>dict</b>(1), <b>dictd</b>(8), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-gunzip/">gunzip</a></b>(1), <b><a href="/docs/linux/man/1-zcat/">zcat</a></b>(1)</p>
