---

title: "ck_array_put_unique(3)"
name: "ck_array_put_unique"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_put_unique/"
description: "ck_array_put_unique – attempt immediate or deferred insertion of a unique pointer into array"
---

<p><code>ck_array_put_unique</code> – attempt immediate or deferred insertion of a unique pointer into array</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
int
ck_array_put_unique(ck_array_t *array, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_array_put_unique</code>(<var>3</var>) function will attempt to insert the value of <var>pointer</var> into the array pointed to by <var>array</var>. This function may incur additional memory allocations if not enough memory has been allocated in the array for a new entry. The operation is also free to apply the operation immediately if there is an opportunity for elimination with a pending (uncommitted) remove operation. The function will not make any modifications if the pointer already exists in the array.</p> <h2>RETURN VALUES</h2>
<p>This function returns 1 if the pointer already exists in the array. It returns 0 if the put operation succeeded. It returns -1 on error due to internal memory allocation failures.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_init/">ck_array_init</a>(3), <a href="/docs/linux/man/3-ck_array_commit/">ck_array_commit</a>(3), <a href="/docs/linux/man/3-ck_array_put/">ck_array_put</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_deinit/">ck_array_deinit</a>(3) <a href="/docs/linux/man/3-ck_array_length/">ck_array_length</a>(3), <a href="/docs/linux/man/3-ck_array_buffer/">ck_array_buffer</a>(3), <a href="/docs/linux/man/3-ck_array_initialized/">ck_array_initialized</a>(3), <a href="/docs/linux/man/3-ck_array_foreach/">CK_ARRAY_FOREACH</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
