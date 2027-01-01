---
title: "gd_error_string(3)"
name: "gd_error_string"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_error_string/"
description: "gd_error, gd_error_string – report a GetData library error"
---

<p>gd_error, gd_error_string – report a GetData library error</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
int gd_error(const DIRFILE *dirfile);
char *gd_error_string(const DIRFILE *dirfile, char *buffer, size_t buflen);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_error</b>() function determines the success or failure of the most recent GetData library function call that operated on <i>dirfile</i>. If the last call succeeded, <b>gd_error</b>() will return <b>GD_E_OK</b> (which equals zero). If the last call failed, <b>gd_error</b>() returns a negative-valued error code indicating the cause of the failure. Possible codes vary from function to function. See corresponding manual page of the function that failed for a list of possible codes.</p>
<p>The <b>gd_error_string</b>() function behaves similarly, but composes a string describing the error. If <i>buffer</i> is not NULL, the string is written to this memory location. At most <i>buflen</i> characters will be written including the terminating NUL byte. If <i>buffer</i> is not large enough to hold the entire string, the string will be truncated, but the truncated string will still be NUL-terminated.</p>
<p>If <i>buffer</i> is NULL, <b>gd_error_string</b>() will allocate a string of sufficient length on the heap. In this case, <i>buflen</i> is ignored. By default, <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) is used to allocate this buffer, but an alternate memory manager may be specified by calling <b>gd_alloc_funcs</b>(3) before calling this function. The caller is responsible for deallocating this string when it is no longer needed.</p>
<p>The functions <b>gd_alloc_funcs</b>(3), <b>gd_error_count</b>(3), <b>gd_flags</b>(3), <b>gd_free_entry_strings</b>(3), <b>gd_mplex_lookback</b>(3), and <b>gd_parser_callback</b>(3) are ignored by these functions, since they always succeed. Previous <b>gd_error()</b> and <b>gd_error_string()</b> calls are also ignored.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>gd_error</b>() function always returns the integer error code of the last library call on the supplied DIRFILE object.</p>
<p>If <i>buffer</i> is non-NULL, <b>gd_error_string</b>() returns <i>buffer</i>, unless <i>buflen</i> is less than one, in which case it returns NULL. If <i>buffer</i> is NULL, this function returns a newly allocated string of sufficient length which should be deallocated by the caller, or NULL, if memory allocation failed.</p>
 <h2>HISTORY</h2>
<p>The <b>get_error_string</b>() function appeared in GetData-0.3.0.</p>
<p>The <b>get_error</b>() function appeared in GetData-0.4.0. Before this, the error code was directly accessible via the <i>dirfile</i><b>-&gt;</b><i>error</i> member in the <b>DIRFILE</b> structure.</p>
<p>In GetData-0.7.0, these functions were renamed to <b>gd_error</b>() and <b>gd_error_string</b>(). This is also the first release in which <b>gd_error_string</b>() would allocate a buffer for the error string if passed NULL.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_error_count</b>(3)</p>
