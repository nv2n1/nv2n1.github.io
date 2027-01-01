---
title: "gd_linterp_tablename(3)"
name: "gd_linterp_tablename"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_linterp_tablename/"
description: "gd_linterp_tablename – retrieve the pathname of a look-up table in a Dirfile"
---

<p>gd_linterp_tablename – retrieve the pathname of a look-up table in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
char *gd_linterp_tablename(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_linterp_tablename</b>() function retrieves the pathname of the look-up table (LUT) used by the <b>LINTERP</b> field specified by <i>field_code</i> in the dirfile specified by <i>dirfile</i>. If <i>field_code</i> contains a valid representation suffix, it will be ignored.</p>
<p>Note: this function returns a fully canonicalised, absolute path. The value of the <i>table</i> member in a <b>gd_entry_t</b> object (see <b>gd_entry</b>(3)) is the path which appears in the format specification on disk, which may be a path relative to the fragment directory.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_linterp_tablename</b>() returns the full pathname of the LUT associated with the specified field in a newly-allocated buffer. By default, this buffer is allocated with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), but a different memory manager may be specified by calling <b>gd_alloc_funcs</b>(3) before calling this function. The caller is responsible for deallocating the returned buffer.</p>
<p>On error, this function returns NULL and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The field specified by <i>field_code</i> was not a <b>LINTERP</b> field.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_linterp_tablename</b>() function appeared in GetData-0.8.1.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alloc_funcs</b>(3), <b>gd_entry</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
