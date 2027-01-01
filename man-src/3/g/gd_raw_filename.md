---
title: "gd_raw_filename(3)"
name: "gd_raw_filename"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_raw_filename/"
description: "gd_raw_filename – retrieve the pathname of a binary file in a Dirfile"
---

<p>gd_raw_filename – retrieve the pathname of a binary file in a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
char *gd_raw_filename(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_raw_filename</b>() function reports the pathname of the file backing the <b>RAW</b> field specified by <i>field_code</i> in the dirfile specified by <i>dirfile</i>. If <i>field_code</i> contains a valid representation suffix, it will be ignored.</p>
 <h2>RETURN VALUE</h2>
<p>On success, <b>gd_raw_filename</b>() returns the full pathname of the binary file associated with the specified field in a newly-allocated buffer. By default, this buffer is allocated with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), but a different memory manager may be specified by calling <b>gd_alloc_funcs</b>(3) before calling this function. The caller is responsible for deallocating the returned buffer.</p>
<p>On error, this function returns NULL and stores a negative-valued error code in the <b>DIRFILE</b> object which may be retrieved by a subsequent call to <b>gd_error</b>(3). Possible error codes are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The field specified by <i>field_code</i> was not found.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd> 
<dt><b>GD_E_BAD_FIELD_TYPE</b></dt> 
<dd>The field specified by <i>field_code</i> was not a <b>RAW</b> field.</dd> 
<dt><b>GD_E_UNKNOWN_ENCODING</b></dt> 
<dd>The encoding scheme of the specified field could not be determined or was not understood by GetData.</dd>
</dl>
<p>A descriptive error string for the error may be obtained by calling <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>get_raw_filename</b>() function appeared in GetData-0.4.2. Memory for the string it returned was managed by GetData.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_raw_filename</b>().</p>
<p>In GetData-0.8.0, the returned string changed to a malloc'd buffer, and the responsibility for freeing the buffer passed to the caller.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>gd_entry</b>(3), <b>gd_error</b>(3), <b>gd_error_string</b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5), <a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a>(5), <a href="/docs/linux/man/5-dirfile-format/">dirfile-format</a>(5)</p>
