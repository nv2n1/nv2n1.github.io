---

title: "ck_array_commit(3)"
name: "ck_array_commit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_commit/"
description: "ck_array_commit – linearization point for mutations before commit call"
---

<p><code>ck_array_commit</code> – linearization point for mutations before commit call</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
bool
ck_array_commit(ck_array_t *array);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_array_commit</code>(<var>3</var>) function will commit any pending put or remove operations associated with the array. The function may end up requesting the safe reclamation of memory actively being iterated upon by other threads.</p> <h2>RETURN VALUES</h2>
<p>This function returns true if the commit operation succeeded. It will return false otherwise, and pending operations will not be applied.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_init/">ck_array_init</a>(3), <a href="/docs/linux/man/3-ck_array_put/">ck_array_put</a>(3), <a href="/docs/linux/man/3-ck_array_put_unique/">ck_array_put_unique</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_deinit/">ck_array_deinit</a>(3) <a href="/docs/linux/man/3-ck_array_length/">ck_array_length</a>(3), <a href="/docs/linux/man/3-ck_array_buffer/">ck_array_buffer</a>(3), <a href="/docs/linux/man/3-ck_array_initialized/">ck_array_initialized</a>(3), <a href="/docs/linux/man/3-ck_array_foreach/">CK_ARRAY_FOREACH</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
