---
title: "gd_endianness(3)"
name: "gd_endianness"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_endianness/"
description: "gd_endianness – report the byte sex of fields in a Dirfile"
---

<p>gd_endianness – report the byte sex of fields in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
unsigned long gd_endianness(DIRFILE *dirfile, int fragment_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_endianness</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and retrieves the byte sex of the fragment indexed by <i>fragment_index</i>. The byte sex of a fragment indicates the endianness of data files associated with <b>RAW</b> fields defined in the specified fragment. The endianness of a fragment containing no <b>RAW</b> fields is not meaningful.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_endianness</b>() returns the byte sex of the specified fragment, which will be either <b>GD_BIG_ENDIAN</b> or <b>GD_LITTLE_ENDIAN</b>. This will be bitwise-or'd with either <b>GD_ARM_ENDIAN</b> or <b>GD_NOT_ARM_ENDIAN</b>, indicating whether double-precision floating point data in this fragment are stored in the old ARM middle-endian format.</p>
<p>On error, this function returns zero and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_endianness</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_endianness</b>(). This version also added the <b>GD_ARM_ENDIAN</b> and <b>GD_NOT_ARM_ENDIAN</b> flags.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_endianness</b>(3), <b>gd_getdata</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
