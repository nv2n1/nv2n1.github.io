---

title: "ck_array_deinit(3)"
name: "ck_array_deinit"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_deinit/"
description: "ck_array_deinit – destroy and deinitialize a pointer array"
---

<p><code>ck_array_deinit</code> – destroy and deinitialize a pointer array</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
void
ck_array_deinit(ck_array_t *array, bool defer);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_array_deinit</code>(<var>3</var>) destroys the memory associated with the array pointed to by <var>array</var>. The <var>defer</var> argument is true if the allocator must destroy the memory using safe memory reclamation or false if the allocator can destroy this memory immediately.</p> <h2>RETURN VALUES</h2>
<p>This function has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_commit/">ck_array_commit</a>(3), <a href="/docs/linux/man/3-ck_array_put/">ck_array_put</a>(3), <a href="/docs/linux/man/3-ck_array_put_unique/">ck_array_put_unique</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_init/">ck_array_init</a>(3) <a href="/docs/linux/man/3-ck_array_length/">ck_array_length</a>(3), <a href="/docs/linux/man/3-ck_array_buffer/">ck_array_buffer</a>(3), <a href="/docs/linux/man/3-ck_array_initialized/">ck_array_initialized</a>(3), <a href="/docs/linux/man/3-ck_array_foreach/">CK_ARRAY_FOREACH</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
