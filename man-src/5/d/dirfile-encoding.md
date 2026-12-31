---
title: "dirfile-encoding(5)"
name: "dirfile-encoding"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dirfile-encoding/"
description: "dirfile-encoding – dirfile database encoding schemes"
---

<p>dirfile-encoding – dirfile database encoding schemes</p> <h2>DESCRIPTION</h2>
<p>The <i>Dirfile Standards</i> indicate that <b>RAW</b> fields defined in the database are accompanied by binary files containing the field data in the specified simple data type. In certain situations, it may be advantageous to convert the binary files in the database into a more convenient form. This is accomplished by <i>encoding</i> the binary file into the alternate form. A common use-case for encoding a binary file is to compress it to save disk space. Only data is modified by an encoding scheme. Database metadata is never encoded.</p>
<p>Support for encoding schemes is optional. An implementation need not support any particular encoding scheme, or may only support certain operations with it, but should expect to encounter unknown encoding schemes and fail gracefully in such situations.</p>
<p>Additionally, how a particular encoding is implemented is not specified by the Dirfile Standards, but, for purposes of interoperability, all dirfile implementations are encouraged to support the encoding implementation used by the GetData dirfile reference implementation, elaborated below.</p>
<p>An encoding scheme is local to the particular <i>format specification fragment</i> in which it is indicated. This allows a single dirfile to have binary files which are stored using multiple encodings, by having them defined in multiple fragments.</p>
<p>The rest of this manual page discusses specifics of the encoding framework implemented in the GetData library, and does not constitute part of the Dirfile Standards.</p>
 <h2>THE GETDATA ENCODING FRAMEWORK</h2>
<p>The GetData library provides an encoding framework which abstracts binary file I/O, allowing for generic support for a wide variety of encoding schemes. Functions which may make use of the encoding framework are:</p>
<dl> 
 
<dd><b>gd_add</b>(3), <b>gd_add_raw</b>(3), <b>gd_add_spec</b>(3), <b>gd_alter_encoding</b>(3), <b>gd_alter_endianness</b>(3), <b>gd_alter_frameoffset</b>(3), <b>gd_alter_entry</b>(3), <b>gd_alter_raw</b>(3), <b>gd_alter_spec</b>(3), <b>gd_flush</b>(3), <b>gd_getdata</b>(3), <b>gd_malter_spec</b>(3), <b>gd_move</b>(3), <b>gd_nframes</b>(3), <b>gd_putdata</b>(3), <b>gd_raw_close</b>(3), <b>gd_rename</b>(3), and <b>gd_sync</b>(3).</dd>
</dl>
<p>Most of the encodings supported by GetData are implemented through external libraries which handle the actual file I/O and data translation. All such libraries are optional; a build of the library which omits an external library will lack support for the associated encoding scheme. In this case, GetData will still properly identify the encoding scheme, but attempts to use GetData for file I/O via the encoding will fail with the <b>GD_E_UNSUPPORTED</b> error code.</p>
<p>GetData discovers the encoding scheme of a particular RAW field by noting the filename extension of files associated with the field. Binary files which form an unencoded dirfile have no file extension. The file extension used by the other encodings are noted below. Encoding discovery proceeds by searching for files with the known list of file extensions (in an unspecified order) and stopping when the first successful match is made. Because of this, when the a field has multiple data files with different, supported file extensions which could legitimately be associated with it, the encoding scheme discovered by GetData is not well defined.</p>
<p>In addition to raw (unencoded) data, GetData supports nine other encoding schemes: <i>text</i> encoding, <i>bzip2</i> encoding, <i>flac</i> encoding, <i>gzip</i> encoding, <i>lzma</i> encoding, <i>sie</i> (sample-index encoding), <i>slim</i> encoding, <i>zzip</i> encoding, and <i>zzslim</i> encoding, all discussed below.</p>
<p>The text encoding and the sample-index encoding are implemented by GetData natively and need no external library. As a result, they are always present in the library.</p>
 <h3>Out-of-place writes</h3>
<p>Some of the encodings listed below only support writing via out-of-place writes; that is, raw files are written in a temporary location and only moved into place when closed. As a result, writing to these encodings requires making a copy of the whole binary data file. A further side effect of this is that a third-party trying to concurrently read a Dirfile which is being written to using one of these encodings usually doesn't work.</p>
<p>Within GetData, reading from a field so encoded after writing to it will cause writing to the temporary file to be finished and then the file moved into place before the read occurs, which may take some time to do. Encodings which perform out-of-place writes are: <i>bzip2</i>, <i>flac</i>, <i>gzip</i>, and <i>lzma</i>.</p>
 <h3>BZip2 Encoding</h3>
<p>The BZip2 Encoding reads compressed raw binary files using the Burrows-Wheeler block sorting text compression algorithm and Huffman coding, as implemented in the bzip2 format. GetData's BZip2 Encoding scheme is implemented through the <i>bzip2 compression library</i> written by Julian Seward. All operations are supported by the BZip2 Encoding, but writing occurs out-of-place. See the <b>Out-of-place writes</b> section above for details.</p>
<p>GetData caches an uncompressed megabyte of data at a time to speed access times. A call to <b>gd_nframes</b>(3) requires decompression of the entire binary file to determine its uncompressed size, and may take some time to complete. The file extension of the BZip2 Encoding is <b>.bz2</b>.</p>
 <h3>FLAC Encoding</h3>
<p>The FLAC Encoding compresses raw binary files using the Free Lossless Audio Codec. GetData's FLAC Encoding scheme is implemented through the libFLAC reference implementation developed by Josh Coalson and the Xiph.Org Foundation. All operations are supported by the FLAC Encoding, but writing occurs out-of-place. See the <b>Out-of-place writes</b> section above for details.</p>
<p>The FLAC format only permits samples up to 32-bits, but the libFLAC reference codec can only handle samples up to 24-bits. GetData gets around this by slicing data that is wider than 16-bits into multiple channels (2, 4, or 8, depending on width). For big-ended data, the most-significant 16-bits are in channel 0, the second 16-bits in channel 1, &amp;c. For little-ended data, this is reversed, with the least significant word in channel 0.</p>
<p>The sample rate specified in the FLAC header is ignored and may be any valid value. FLAC files written by GetData use a sample rate of 1 Hz. The file extension of the FLAC Encoding is <b>.flac</b>. The Ogg container format is not supported.</p>
 <h3>GZip Encoding</h3>
<p>The GZip Encoding compresses raw binary files using Lempel-Ziv coding (LZ77) as implemented in the gzip format. GetData's GZip Encoding scheme is implemented through the <i>zlib compression library</i> written by Jean-loup Gailly and Mark Adler. All operations are supported by the GZip Encoding, but writing occurs out-of-place. See the <b>Out-of-place writes</b> section above for details.</p>
<p>To speed the operation of <b>gd_nframes</b>(3), the GZip Encoding takes the uncompressed size of the file the gzip footer, which contains the file's uncompressed size in bytes, modulo 2**32. As a result, using a field with an (uncompressed) binary file size larger than 4 GiB as the reference field will result in the wrong number of frames being reported. The file extension of the GZip Encoding is <b>.gz</b>.</p>
 <h3>LZMA Encoding</h3>
<p>The LZMA Encoding reads compressed raw binary files using the Lempel-Ziv Markov Chain Algorithm (LZMA) as implemented in the xz container format. GetData's LZMA Encoding scheme is implemented through the <i>lzma library</i>, part of the <i>XZ Utils</i> suite written by Lasse Collin, Ville Koskinen, and Igor Pavlov. All operations are supported by the LZMA Encoding, but writing occurs out-of-place. See the <b>Out-of-place writes</b> section above for details. Writing is supported only for the .xz container format, and not for the obsolete .lzma format, which can still be read.</p>
<p>GetData caches an uncompressed megabyte of data at a time to speed access times. A call to <b>gd_nframes</b>(3) requires decompression of the entire binary file to determine its uncompressed size, and may take some time to complete. The file extension of the LZMA Encoding is <b>.xz</b>, or <b>.lzma</b>.</p>
 <h3>Sample-Index Encoding</h3>
<p>The Sample-Index Encoding (SIE) compresses raw binary data by replacing runs of repeated data, similar to run-length encoding. SIE files contain binary records consisting of a 64-bit sample number followed by a datum (the size and format of which is determined by the RAW field's data type in the format metadata). The sample number indicates the last sample of the field which has the specified value. The first sample with the value is the sample immediately following the data in the previous record, or sample number zero, for the first record. Sample numbers are relative to any <b>/FRAMEOFFSET</b> specified in the Dirfile metadata. All operations are supported by the Sample-Index Encoding. The file extension of the Sample-Index Encoding is <b>.sie</b>.</p>
 <h3>Slim Encoding</h3>
<p>The Slim Encoding reads compressed raw binary files using the slimlib compression library written by Joseph Fowler. The slimlib library was developed at Princeton University to compress dirfile-like data. GetData's Slim Encoding framework currently lacks write capabilities; as a result, the Slim Encoding does not support function which modify binary files. The file extension of the Slim Encoding is <b>.slm</b>.</p>
<p>Using the Slim Encoding with GetData may result in unexpected, but manageable, memory usage. See the <b>gd_getdata</b>(3) manual page for details.</p>
 <h3>Text Encoding</h3>
<p>The Text Encoding replaces the binary data files with 7-bit ASCII files containing a decimal text encoding of the data, one sample per line. All operations are supported by the Text Encoding. The file extension of the Text Encoding is <b>.txt</b>.</p>
 <h3>ZZip Encoding</h3>
<p>The ZZip Encoding reads compressed raw binary files using the DEFLATE algorithm as implemented in the PKWARE ZIP archive container format. GetData's ZZip Encoding scheme is implemented through the <i>zzip library</i> written by Tomi Ollila and Guido Draheim. The ZZip Encoding framework currently lacks write capabilities; as a result the ZZip Encoding does not support functions which modify binary data.</p>
<p>Unlike most encoding schemes, the ZZip encoding merges all binary data files defined in a given fragment into a single ZIP archive. The name of this archive is <i>raw.zip</i> by default, but a different name may be specified using the second parameter to the <b>/ENCODING</b> directive. For example,</p>
<dl> 
 
<dd><b>/ENCODING zzip</b> archive</dd>
</dl>
<p>indicates that the ZIP archive is called <i>archive.zip</i>. The file extension of the ZZip Encoding is <b>.zip</b>.</p>
 <h3>ZZSlim Encoding</h3>
<p>The ZZSlim Encoding is a convolution of the Slim Encoding and the ZZip Encoding. To create ZZSlim Encoded files, first the raw data are compressed using the slim library, and then these slim-compressed files are archived (and compressed again) into a ZIP archive. As with the ZZip Encoding, the ZIP archive is <i>raw.zip</i> by default, but a different name may be specified with the <b>/ENCODING</b> directive.</p>
<p>Notably, since the archives have the same name as ZZip Encoded data, automatic encoding detection on ZZSlim Encoded data always fails: they are incorrectly identified as simply ZZip Encoded. As a result, an <b>/ENCODING</b> directive in the format file or else a <b>GD_ZZSLIM_ENCODED</b> flag passed to <b>gd_open</b>(3) is required to read ZZSlim encoded data. The file extension of the ZZSlim Encoding is <b>.zip</b>.</p>
<p>Using the ZZSlim Encoding with GetData may result in unexpected, but manageable, memory usage. See the <b>gd_getdata</b>(3) manual page for details.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written by D. V. Wiebe &lt;dvw@ketiltrout.net&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1), <b><a href="/docs/linux/man/1-flac/">flac</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/3-zlib/">zlib</a></b>(3), <b><a href="/docs/linux/man/5-dirfile/">dirfile</a></b>(5), <b><a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a></b>(5)</p>
