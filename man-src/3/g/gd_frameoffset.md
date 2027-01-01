---
title: "gd_frameoffset(3)"
name: "gd_frameoffset"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_frameoffset/"
description: "gd_frameoffset – report the starting frame of fields in a Dirfile"
---

<p>gd_frameoffset – report the starting frame of fields in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
off_t gd_frameoffset(DIRFILE *dirfile, int fragment_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_frameoffset</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns the frame offset (see <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)) for the fragment indexed by <i>fragment_index</i>. The frame offset of a fragment indicate the frame number of the first sample of data stored in binary files associated with <b>RAW</b> fields defined in the specified fragment. The frame offset of a fragment containing no <b>RAW</b> fields is ignored.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_frameoffset</b>() returns a non-negative integer containing the frame offset of the specified fragment. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_frameoffset</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_frameoffset</b>().</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alter_frameoffset</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
