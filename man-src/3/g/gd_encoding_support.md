---
title: "gd_encoding_support(3)"
name: "gd_encoding_support"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_encoding_support/"
description: "gd_encoding_support – determine GetData library support for data encodings"
---

<p>gd_encoding_support – determine GetData library support for data encodings</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_encoding_support(unsigned long encoding);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_encoding_support</b>() function reports whether the Dirfile encoding specified by <i>encoding</i> is supported by the GetData library. The <i>encoding</i> argument should be one of the following symbols, indicating the encoding type:</p>
<dl> 
 
<dd><b>GD_UNENCODED</b>, <b>GD_BZIP2_ENCODED</b>, <b>GD_FLAC_ENCODED</b>, <b>GD_GZIP_ENCODED</b>, <b>GD_LZMA_ENCODED</b>, <b>GD_SIE_ENCODED</b>, <b>GD_SLIM_ENCODED</b>, <b>GD_TEXT_ENCODED</b>, <b>GD_ZZIP_ENCODED</b>, <b>GD_ZZSLIM_ENCODED</b>.</dd>
</dl>
<p>See <b>gd_open</b>(3) and <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for the meanings of these symbols and details on the known encoding schemes.</p>
 <h2>RETURN VALUE</h2>
<p>The function <b>gd_encoding_support</b>() returns <b>GD_RDWR</b> if the GetData library can read from and write to the specified encoding, <b>GD_RDONLY</b> if the GetData library can only read from the specified encoding, or -1 if neither reading nor writing is supported, or if <i>encoding</i> was not one of the symbols listed above.</p>
 <h2>NOTES</h2>
<p>GetData's encoding support framework is more finely grained than the three-way system reported by this function. It is possible for the library to have partial support for reading or writing a particular encoding. This function will only report positive support if <i>all</i> functions of a given class (read-only or read-write) are supported.</p>
<p>Furthermore, encoding types can have multiple subtypes with different degrees of support. This function reports the support of the <i>most supported</i> subtype. For example, the LZMA encoding framework can read both the .lzma and .xz container formats, but only write .xz files. If LZMA support is available, this function will return <b>GD_RDWR</b> when passed <b>GD_LZMA_ENCODED</b>.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_encoding_support</b>() function appeared in GetData-0.9.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_encoding</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5)</p>
