---
title: "gd_malter_spec(3)"
name: "gd_malter_spec"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_malter_spec/"
description: "gd_alter_spec, gd_malter_spec – modify a field in a Dirfile"
---

<p>gd_alter_spec, gd_malter_spec – modify a field in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_alter_spec(DIRFILE *dirfile, const char *line, int recode);
int gd_malter_spec(DIRFILE *dirfile, const char *line, const char *parent, int recode);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_alter_spec</b>() function modifies the field described by the field specification line in <i>line</i> to the dirfile specified by <i>dirfile</i>. The <b>gd_malter_spec</b>() function behaves similarly, but modifies the metafield under the field indicated by the field code <i>parent</i>. Field specification lines are described in detail in <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5).</p>
<p>The name of the field to be modified, which must already exist, will be obtained from the field specification line. When adding a metafield, <i>line</i> should only contain a field specification, and not a <b>/META</b> directive.</p>
<p>If the modified field is of type <b>RAW</b> and the <i>recode</i> argument is non-zero, the binary file associated with the field will be converted for changes in data type and samples-per-frame. In this case, the field's I/O pointer will be reset to the beginning-of-frame. If <i>recode</i> is zero, no binary file conversion will take place.</p>
<p>If the modified field is of type <b>LINTERP</b> and the <i>recode</i> argument is non-zero, the look-up table file will be moved if <i>line</i> specifies a different path, overwriting an existing file with the new pathname, if present. If the field specified by <i>field_code</i> is of type other than <b>RAW</b> or <b>LINTERP</b>, the <i>recode</i> argument is ignored.</p>
<p>Passing these functions a directive line instead of a field specification line will result in a syntax error. These functions never call the registered parser callback function, even if <i>line</i> contains a syntax error.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_alter_spec</b>() and <b>gd_malter_spec</b>() return zero. On error, it returns a negative-valued error code. Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ACCMODE</b></dt> 
<dd>The specified dirfile was opened read-only.</dd> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified in <i>line</i> was not found, or the <i>parent</i> field code was not found.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_FORMAT</b></dt> 
<dd>A syntax error was encountered in <i>line</i>.</dd> 
<dt><b>GD_E_IO</b></dt> 
<dd>An I/O error occurred while translating the binary file associated with a modified <b>RAW</b> field, or an I/O error occurred while attempting to rename a <b>LINTERP</b> table file.</dd> 
<dt><b>GD_E_LINE_TOO_LONG</b></dt> 
<dd>The supplied <i>line</i> was longer than the parser was able to deal with. Line lengths are limited by the storage size of <b>size_t</b>.</dd> 
<dt><b>GD_E_PROTECTED</b></dt> 
<dd>The metadata of the fragment was protected from change. Or, a request to translate the binary file associated with a <b>RAW</b> field was attempted, but the data of the fragment was protected.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment is not known to the library. As a result, the library was unable to translate the binary file be associated with a modified <b>RAW</b> field.</dd> 
<dt><b>GD_E_UNSUPPORTED</b></dt> 
<dd>The encoding scheme of the indicated format specification fragment does not support translating the empty binary file associated with a modified <b>RAW</b> field.</dd>
</dl>
<p>The error code is also stored in the <b>DIRFILE</b> object and may be retrieved after this function returns by calling <b>gd_error</b>(3). A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The functions <b>dirfile_alter_spec</b>() and <b>dirfile_malter_spec</b>() appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, these functions were renamed to <b>gd_alter_spec</b>() and <b>gd_malter_spec.</b>()</p>
<p>In GetData-0.10.0, the error return from these functions changed from -1 to a negative-valued error code.</p>
 <h2>SEE ALSO</h2>
<p>Any of the <b>gd_alter_</b>&lt;entry-type&gt; functions (e.g., <b>gd_alter_bit</b>(3)), <b>gd_alter_spec</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b>gd_metaflush</b>(3), <b>gd_open</b>(3), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
