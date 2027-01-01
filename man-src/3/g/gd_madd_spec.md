---
title: "gd_madd_spec(3)"
name: "gd_madd_spec"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_madd_spec/"
description: "gd_add_spec, gd_madd_spec – add a field to a Dirfile"
---

<p>gd_add_spec, gd_madd_spec – add a field to a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_add_spec(DIRFILE *dirfile, const char *line, int fragment_index);
int gd_madd_spec(DIRFILE *dirfile, const char *line, const char *parent);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_add_spec</b>() function adds the field described by the field specification line in <i>line</i> to the dirfile specified by <i>dirfile</i>. The <b>gd_madd_spec</b>() function behaves similarly, but adds the field as a metafield under the field indicated by the field <i>parent</i>. Field specification lines are described in detail in <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5). Since Standards Version 7 (see <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)) permits specifying metafield without the use of the <b>/META</b> directive, <b>gd_add_spec</b>() may also be used to add metafields, by specifying the metafield's full field code. See <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5) for full details.</p>
<p>When using <b>gd_madd_spec</b>(), <i>line</i> should only contain a field specification, and not a <b>/META</b> directive.</p>
<p>Passing these functions a directive line instead of a field specification line will result in a syntax error. These functions never call the registered parser callback function, even if <i>line</i> contains a syntax error.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_add_spec</b>() and <b>gd_madd_spec</b>() return zero. On error, a negative-valued error code is returned. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The <i>parent</i> field code was not found, or was already a metafield.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_INDEX</b></dt> 
<dd>The <i>fragment_index</i> argument was out of range.</dd> 
<dt><b>GD_E_FORMAT</b></dt> 
<dd>A syntax error was encountered in <i>line</i>.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while creating an empty binary file to be associated with a newly added <b>RAW</b> field.</dd> 
<dt><b>GD_E_LINE_TOO_LONG</b></dt> 
<dd>The supplied <i>line</i> was longer than the parser was able to deal with. Line lengths are limited by the storage size of <b>size_t</b>.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment was protected from change. Or, the creation of a <b>RAW</b> field was attempted and the data of the fragment was protected.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment is not known to the library. As a result, the library was unable to create an empty binary file to be associated with a newly added <b>RAW</b> field.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment does not support creating an empty binary file to be associated with a newly added <b>RAW</b> field.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The functions <b>dirfile_add_spec</b>() and <b>dirfile_madd_spec</b>() appeared in GetData-0.4.0.</p>
<p>In GetData-0.7.0, these functions were renamed to <b>gd_add_spec</b>() and <b>gd_madd_spec</b>().</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_add</b>(3), all the <b>gd_add_</b>&lt;entry-type&gt; functions (e.g., <b>gd_add_bit</b>(3)), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_madd</b>(3), all the <b>gd_madd_</b>&lt;entry-type&gt; functions (e.g., <b>gd_madd_bit</b>(3)), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
