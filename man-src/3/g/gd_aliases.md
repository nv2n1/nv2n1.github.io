---
title: "gd_aliases(3)"
name: "gd_aliases"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_aliases/"
description: "gd_aliases – retrieve a list of aliases for a field in a Dirfile database"
---

<p>gd_aliases – retrieve a list of aliases for a field in a Dirfile database</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
const char **gd_aliases(DIRFILE *dirfile, const char *field_code);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_aliases</b>() function queries a <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5) database specified by <i>dirfile</i> and returns a read-only list of aliases of the field specified by <i>field_code</i>.</p>
<p>The <i>dirfile</i> argument must point to a valid DIRFILE object previously created by a call to <b>gd_open</b>(3).</p>
<p>The array returned will be de-allocated by a call to <b>gd_close</b>(3) and should not be de-allocated by the caller. The list returned should not be assumed to be in any particular order. The array is terminated by a NULL pointer. The number of strings in the array can be obtained from a call to <b>gd_naliases</b>(3).</p>
<p>The caller may not modify any strings in the array, or the array itself. Doing so may cause database corruption. The pointer returned is guaranteed to be valid until <b>gd_aliases</b>() is called again with the same arguments, or until the array is de-allocated by a call to <b>gd_close</b>(3).</p>
 <h2>RETURN VALUE</h2>
<p>Upon successful completion, <b>gd_aliases</b>() returns a pointer to an array of strings containing the values of all the aliases for the specified field. The array is terminated by a NULL pointer. If successful, this list will always contain at least one entry, to wit: <i>field_code</i>.</p>
<p>On error it returns NULL and sets the dirfile error to a non-zero error value. Possible error values are:</p>
<dl> 
<dt><b>GD_E_ALLOC</b></dt> 
<dd>The library was unable to allocate memory.</dd> 
<dt><b>GD_E_BAD_CODE</b></dt> 
<dd>The specified field code was not found in the database.</dd> 
<dt><b>GD_E_BAD_DIRFILE</b></dt> 
<dd>The supplied dirfile was invalid.</dd>
</dl>
<p>The dirfile error may be retrieved by calling <b>gd_error</b>(3). A descriptive error string for the last error encountered can be obtained from a call to <b>gd_error_string</b>(3).</p>
 <h2>HISTORY</h2>
<p>The <b>gd_aliases</b>() function appeared in GetData-0.8.0.</p>
 <h2>SEE ALSO</h2>
<p><b>gd_open</b>(3), <b>gd_alias_target</b>(3), <b>gd_naliases</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
