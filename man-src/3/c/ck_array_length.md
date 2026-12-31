---

title: "ck_array_length(3)"
name: "ck_array_length"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_length/"
description: "ck_array_length – returns the number of pointers committed to an array"
---

<p><code>ck_array_length</code> – returns the number of pointers committed to an array</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
unsigned int
ck_array_length(ck_array_t *array);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_array_length</code>(<var>3</var>) function returns the number of items a concurrent traversal operation would encounter at completion time.</p> <h2>RETURN VALUES</h2>
<p>The number of traversal-visible pointers is returned.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_commit/">ck_array_commit</a>(3), <a href="/docs/linux/man/3-ck_array_put/">ck_array_put</a>(3), <a href="/docs/linux/man/3-ck_array_put_unique/">ck_array_put_unique</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_init/">ck_array_init</a>(3) <a href="/docs/linux/man/3-ck_array_deinit/">ck_array_deinit</a>(3), <a href="/docs/linux/man/3-ck_array_buffer/">ck_array_buffer</a>(3), <a href="/docs/linux/man/3-ck_array_initialized/">ck_array_initialized</a>(3), <a href="/docs/linux/man/3-ck_array_foreach/">CK_ARRAY_FOREACH</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
