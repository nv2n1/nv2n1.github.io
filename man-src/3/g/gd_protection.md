---
title: "gd_protection(3)"
name: "gd_protection"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_protection/"
description: "gd_protection – report the protection level of a Dirfile fragment"
---

<p>gd_protection – report the protection level of a Dirfile fragment</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_protection(DIRFILE *dirfile, int fragment_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_protection</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and determines the advisory protection level for the fragment indexed by <i>fragment_index</i>.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_protection</b>() returns a non-negative integer indicating the the advisory protection level of the specified fragment. This integer will equal one of the following symbols:</p>
<dl> 
 
<dd><b>GD_PROTECT_NONE</b>, <b>GD_PROTECT_FORMAT</b>, <b>GD_PROTECT_DATA</b>,  <b>GD_PROTECT_ALL</b>.</dd>
</dl>
<p>The meaning of these symbols are explained in the <b>gd_alter_protection</b>(3) man page. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_protection</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0 this function was renamed to <b>gd_protection</b>().</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_open</b>(3), <b>gd_alter_protection</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
