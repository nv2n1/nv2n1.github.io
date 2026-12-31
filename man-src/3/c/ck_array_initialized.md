---

title: "ck_array_initialized(3)"
name: "ck_array_initialized"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_initialized/"
description: "ck_array_initialized – indicates whether an array was recently initialized or deinitialized"
---

<p><code>ck_array_initialized</code> – indicates whether an array was recently initialized or deinitialized</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
bool
ck_array_initialized(ck_array_t *array);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_array_initialized</code>(<var>3</var>) can be used to determine whether an array was recently initialized with <code>ck_array_init</code>(<var>3</var>) or deinitialized with <code>ck_array_deinit</code>(<var>3</var>). Behavior is undefined if a user allocates internal allocator data in through other means.</p> <h2>RETURN VALUES</h2>
<p>This function returns true if the array is initialized, and false otherwise.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_commit/">ck_array_commit</a>(3), <a href="/docs/linux/man/3-ck_array_put/">ck_array_put</a>(3), <a href="/docs/linux/man/3-ck_array_put_unique/">ck_array_put_unique</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_init/">ck_array_init</a>(3) <a href="/docs/linux/man/3-ck_array_deinit/">ck_array_deinit</a>(3), <a href="/docs/linux/man/3-ck_array_length/">ck_array_length</a>(3), <a href="/docs/linux/man/3-ck_array_buffer/">ck_array_buffer</a>(3), <a href="/docs/linux/man/3-ck_array_foreach/">CK_ARRAY_FOREACH</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
