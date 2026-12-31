---

title: "ck_array_buffer(3)"
name: "ck_array_buffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_buffer/"
description: "ck_array_buffer – return length and pointer to array of reader-visible pointers"
---

<p><code>ck_array_buffer</code> – return length and pointer to array of reader-visible pointers</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
void *
ck_array_buffer(ck_array_t *array, unsigned int *length);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_array_buffer</code>(<var>3</var>) returns a pointer to the array of pointers currently visible to readers after the last commit operation in <var>array</var>. The unsigned integer pointed to by <var>length</var> is updated to reflect the length of the array.</p> <h2>RETURN VALUES</h2>
<p>This function returns a pointer to an array of pointers.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_commit/">ck_array_commit</a>(3), <a href="/docs/linux/man/3-ck_array_put/">ck_array_put</a>(3), <a href="/docs/linux/man/3-ck_array_put_unique/">ck_array_put_unique</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_init/">ck_array_init</a>(3) <a href="/docs/linux/man/3-ck_array_deinit/">ck_array_deinit</a>(3), <a href="/docs/linux/man/3-ck_array_length/">ck_array_length</a>(3), <a href="/docs/linux/man/3-ck_array_initialized/">ck_array_initialized</a>(3), <a href="/docs/linux/man/3-ck_array_foreach/">CK_ARRAY_FOREACH</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
