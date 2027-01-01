---
title: "gd_alloc_funcs(3)"
name: "gd_alloc_funcs"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_alloc_funcs/"
description: "gd_alloc_funcs – specify an alternate memory manager for GetData's use"
---

<p>gd_alloc_funcs – specify an alternate memory manager for GetData's use</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
void gd_alloc_funcs(void *(*malloc_func)(size_t), void (*free_func)(void*));</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_alloc_funcs</b>() function allows the caller to specify an alternate memory manager for GetData to use when providing dynamically allocated data to the caller. The caller should specify pointers to two functions which mimic the behaviour of the Standard Library's <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and <b><a href="/docs/linux/man/3-free/">free</a></b>(3) functions. Passing NULL is equivalent to passing a pointer to the corresponding Standard Library function, so the default memory manager can be restored by passing all NULLs to this function.</p>
<p>The functions <b>gd_entry</b>(3), <b>gd_error_string</b>(3), <b>gd_fragment_affixes</b>(3), <b>gd_linterp_tablename</b>(3), <b>gd_raw_filename</b>(3), and <b>gd_strtok</b>(3) will use <i>malloc_func</i> to allocate the buffers they return. The function <b>gd_free_entry_strings</b>(3) will use the specified <i>free_func</i> to deallocate entry strings, and that same function will also be used by GetData to deallocate strings returned by any registered parser callback function (see <b>gd_cbopen</b>(3)).</p>
<p>Internally, GetData may still allocate buffers on a different heap, and the caller should not assume that any other pointer returned by the library were allocated with the functions specified by this function. Neither should the caller assume that these functions won't be used by GetData library functions to allocate and deallocate temporary buffers.</p>
<p>Changes made to the memory manager are global across GetData. The caller should only call this function when it is certain that no object allocated with the old memory manager still exists.</p>
<p>This function always succeeds and returns no value.</p>
 <h2>HISTORY</h2>
<p>The <b>gd_alloc_funcs</b>() function appeared in GetData-0.10.0.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-free/">free</a></b>(3), <b>gd_cbopen</b>(3), <b>gd_entry</b>(3), <b>gd_error_string</b>(3), <b>gd_fragment_affixes</b>(3), <b>gd_free_entry_strings</b>(3) <b>gd_linterp_tablename</b>(3), <b>gd_raw_filename</b>(3), <b>gd_strtok</b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</p>
