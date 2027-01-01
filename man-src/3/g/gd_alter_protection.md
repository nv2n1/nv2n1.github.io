---
title: "gd_alter_protection(3)"
name: "gd_alter_protection"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_alter_protection/"
description: "gd_alter_protection – modify the protection level of a Dirfile fragment"
---

<p>gd_alter_protection – modify the protection level of a Dirfile fragment</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_alter_protection(DIRFILE *dirfile, int protection_level, int fragment_index);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_alter_protection</b>() function sets the advisory protection level of the format specification fragment given by <i>fragment_index</i> to <i>protection_level</i> in the <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i>.</p>
<p>The <i>protection_level</i> argument should be one of the following:</p>
<dl> 
<dt><b>GD_PROTECT_NONE</b></dt> 
<dd>Indicating that the fragment should not be protected at all.</dd> 
<dt><b>GD_PROTECT_FORMAT</b></dt> 
<dd>Indicating that the fragment's metadata should be protected.</dd> 
<dt><b>GD_PROTECT_DATA</b></dt> 
<dd>Indicating that the fragment's binary data should be protected.</dd> 
<dt><b>GD_PROTECT_ALL</b></dt> 
<dd>Indicating that both the fragment's metadata and its binary data should be protected. This symbol is equivalent to the bitwise or of <b>GD_PROTECT_FORMAT</b> and <b>GD_PROTECT_DATA</b>.</dd>
</dl>
<p>In addition to being simply a valid fragment index, <i>fragment_index</i> may also be the special value <b>GD_ALL_FRAGMENTS</b>, which indicates that the protection level of all fragments in the database should be changed.</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_alter_protection</b>() returns zero. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ARGUMENT</b></dt> 
<dd>The supplied <i>protection_level</i> was invalid.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The supplied index was out of range.</dd> 
<dt><b>GD_E_BAD_PROTECTION</b></dt> 
<dd>The supplied protection level was invalid.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>NOTES</h2>
<p>This is the only GetData function which ignores the (existing) protection level of a format specification fragment.</p>
 <h2>HISTORY</h2>
<p>The function <b>dirfile_protect</b>() appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_alter_protection</b>().</p>
<p>In GetData-0.10.0, the error return from this function changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_protection</b>(3), <b>gd_open</b>(3)</p>
