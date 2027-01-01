---
title: "gd_free_entry_strings(3)"
name: "gd_free_entry_strings"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_free_entry_strings/"
description: "gd_free_entry_strings – free strings in a GetData gd_entry_t object"
---

<p>gd_free_entry_strings – free strings in a GetData gd_entry_t object</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
gd_entry_t *gd_free_entry_strings(gd_entry_t *entry);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_free_entry_strings</b>() function frees the character strings found in the gd_entry_t object <i>entry</i> which were previously allocated by a call to <b>gd_entry</b>(3). After freeing a string, the associated pointer is set to NULL. If <i>entry</i> is NULL, this function does nothing.</p>
<p>If non-NULL, <i>entry</i> must point to a valid and properly initialised gd_entry_t object, such as that returned by <b>gd_entry</b>(3). By default, strings are deallocated by calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) on each, but a different memory manager may be specified by calling <b>gd_alloc_funcs</b>(3) before calling this function.</p>
<p>See <b>gd_entry</b>(3) for a description of the gd_entry_t data type.</p>
 <h2>RETURN VALUE</h2>
<p>The function <b>gd_free_entry_strings</b>() always returns its input, <i>entry</i>.</p>
 <h2>NOTES</h2>
<p>This function is provided as a convenience only. The caller may deallocate the strings in the <b>gd_entry_t</b> object provided by <b>gd_entry</b>(3) itself simply by calling the deallocator on the each initialised string member, if they prefer to do so.</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_free_entry_strings</b>() function appeared in GetData-0.3.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_free_entry_strings</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>gd_alloc_funcs</b>(3), <b>gd_entry</b>(3)</p>
