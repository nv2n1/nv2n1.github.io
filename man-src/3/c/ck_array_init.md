---

title: "ck_array_init(3)"
name: "ck_array_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_init/"
description: "ck_array_init – initialize a pointer array"
---

<p><code>ck_array_init</code> – initialize a pointer array</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
bool
ck_array_init(ck_array_t *array, unsigned int mode, struct ck_malloc *allocator, unsigned int initial_length);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_array_init</code>(<var>3</var>) function initializes the array pointed to by the argument <var>array</var>. The mode value must be <code>CK_ARRAY_MODE_SPMC</code>. The <var>allocator</var> argument must point to a ck_malloc data structure with valid non-NULL function pointers initialized for malloc, free and realloc. The <var>initial_length</var> specifies the initial length of the array. The value of <var>initial_length</var> must be greater than or equal to 2. An array allows for one concurrent put or remove operations in the presence of any number of concurrent CK_ARRAY_FOREACH operations.</p> <h2>RETURN VALUES</h2>
<p>This function returns true if the array was successfully created. It returns false if the creation failed. Failure may occur due to internal memory allocation failures or invalid arguments.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_commit/">ck_array_commit</a>(3), <a href="/docs/linux/man/3-ck_array_put/">ck_array_put</a>(3), <a href="/docs/linux/man/3-ck_array_put_unique/">ck_array_put_unique</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_deinit/">ck_array_deinit</a>(3) <a href="/docs/linux/man/3-ck_array_length/">ck_array_length</a>(3), <a href="/docs/linux/man/3-ck_array_buffer/">ck_array_buffer</a>(3), <a href="/docs/linux/man/3-ck_array_initialized/">ck_array_initialized</a>(3), <a href="/docs/linux/man/3-ck_array_foreach/">CK_ARRAY_FOREACH</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
