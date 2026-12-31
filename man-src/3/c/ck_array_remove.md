---

title: "ck_array_remove(3)"
name: "ck_array_remove"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_remove/"
description: "ck_array_remove – attempt immediate or deferred removal of a pointer from an array"
---

<p><code>ck_array_remove</code> – attempt immediate or deferred removal of a pointer from an array</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
bool
ck_array_remove(ck_array_t *array, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_array_remove</code>(<var>3</var>) function will attempt to remove the value of <var>pointer</var> into the array pointed to by <var>array</var>. <var>The operation is also free to apply</var> the operation immediately if there is an opportunity for elimination with a pending (uncommitted) put operation. If no elimination was possible, the function may require to allocate more memory.</p> <h2>RETURN VALUES</h2>
<p>This function returns true if the remove operation succeeded. It will return false otherwise due to internal allocation failures or because the value did not exist.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_init/">ck_array_init</a>(3), <a href="/docs/linux/man/3-ck_array_commit/">ck_array_commit</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_put_unique/">ck_array_put_unique</a>(3), <a href="/docs/linux/man/3-ck_array_deinit/">ck_array_deinit</a>(3) <a href="/docs/linux/man/3-ck_array_length/">ck_array_length</a>(3), <a href="/docs/linux/man/3-ck_array_buffer/">ck_array_buffer</a>(3), <a href="/docs/linux/man/3-ck_array_initialized/">ck_array_initialized</a>(3), <a href="/docs/linux/man/3-ck_array_foreach/">CK_ARRAY_FOREACH</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
