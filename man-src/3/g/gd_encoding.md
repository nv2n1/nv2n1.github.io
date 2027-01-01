---
title: "gd_encoding(3)"
name: "gd_encoding"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_encoding/"
description: "gd_encoding – report the binary encoding of data in a Dirfile"
---

<p>gd_encoding – report the binary encoding of data in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
unsigned long gd_encoding(DIRFILE *dirfile, int fragment_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_encoding</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the data encoding for the fragment indexed by <i>fragment_index</i>. The data encoding of a fragment indicate the encoding of data files associated with <b>RAW</b> fields defined in the specified fragment. The encoding of a fragment containing no <b>RAW</b> fields is ignored.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_encoding</b>() returns the binary encoding of the specified fragment, which will one of the following symbols:</p>
<dl> 
 
<dd><b>GD_UNENCODED</b>, <b>GD_BZIP2_ENCODED</b>, <b>GD_FLAC_ENCODED</b>, <b>GD_GZIP_ENCODED</b>, <b>GD_LZMA_ENCODED</b>, <b>GD_SIE_ENCODED</b>, <b>GD_SLIM_ENCODED</b>, <b>GD_TEXT_ENCODED</b>, <b>GD_ZZIP_ENCODED</b>, <b>GD_ZZSLIM_ENCODED</b>, <b>GD_ENC_UNSUPPORTED</b>.</dd>
</dl>
<p>If the encoding scheme specified in the dirfile metadata is unknown to GetData, <b>GD_ENC_UNSUPPORTED</b> will be returned. See <b>gd_open</b>(3) and <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5) for the meanings of the other symbols and details on the supported encoding schemes.</p>
<p>On error, this function returns zero and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_encoding</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_encoding</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_encoding</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_getdata</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5)</p>
