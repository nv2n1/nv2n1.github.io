---

title: "malloc_get_state(3)"
name: "malloc_get_state"
section: "3"
letter: "m"
url: "/docs/linux/man/3-malloc_get_state/"
description: "malloc_get_state, malloc_set_state – record and restore state of malloc implementation"
---

<p>malloc_get_state, malloc_set_state – record and restore state of malloc implementation</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;malloc.h&gt;
void *malloc_get_state(void);
int malloc_set_state(void *state);</code></pre><h2>DESCRIPTION</h2>
<p><i>Note</i>: these functions are removed in glibc 2.25.</p>
<p>The <b>malloc_get_state</b>() function records the current state of all <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) internal bookkeeping variables (but not the actual contents of the heap or the state of <b><a href="/docs/linux/man/3-malloc_hook/">malloc_hook</a></b>(3) functions pointers). The state is recorded in a system-dependent opaque data structure dynamically allocated via <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and a pointer to that data structure is returned as the function result. (It is the caller's responsibility to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) this memory.)</p>
<p>The <b>malloc_set_state</b>() function restores the state of all <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) internal bookkeeping variables to the values recorded in the opaque data structure pointed to by <i>state</i>.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>malloc_get_state</b>() returns a pointer to a newly allocated opaque data structure. On error (for example, memory could not be allocated for the data structure), <b>malloc_get_state</b>() returns NULL.</p>
<p>On success, <b>malloc_set_state</b>() returns 0. If the implementation detects that <i>state</i> does not point to a correctly formed data structure, <b>malloc_set_state</b>() returns -1. If the implementation detects that the version of the data structure referred to by <i>state</i> is a more recent version than this implementation knows about, <b>malloc_set_state</b>() returns -2.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>malloc_get_state (), malloc_set_state ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>NOTES</h2>
<p>These functions are useful when using this <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) implementation as part of a shared library, and the heap contents are saved/restored via some other method. This technique is used by GNU Emacs to implement its &quot;dumping&quot; function.</p>
<p>Hook function pointers are never saved or restored by these functions, with two exceptions: if malloc checking (see <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3)) was in use when <b>malloc_get_state</b>() was called, then <b>malloc_set_state</b>() resets malloc checking hooks if possible; if malloc checking was not in use in the recorded state, but the caller has requested malloc checking, then the hooks are reset to 0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-mallopt/">mallopt</a></b>(3)</p>
