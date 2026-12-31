---
title: "ck_array_foreach(3)"
name: "ck_array_foreach"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_array_foreach/"
description: "CK_ARRAY_FOREACH – iterate through an array"
---

<p><code>CK_ARRAY_FOREACH</code> – iterate through an array</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_array.h&gt;
bool
CK_ARRAY_FOREACH(ck_array_t *array, ck_array_iterator_t *iterator, void **b);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>CK_ARRAY_FOREACH</code>(<var>3</var>) macro iterates through the array pointed to by <var>array</var>. A pointer to an iterator object must be specified by <var>iterator</var> and <var>b</var> must point to a void pointer.</p> <h2>EXAMPLE</h2> <pre>#include &lt;ck_array.h&gt;

/* Assume this was already previously initialized. */
ck_array_t array;

void
example(void)
{
	ck_array_iterator_t iterator;
	void *pointer;

	CK_ARRAY_FOREACH(&amp;array, &amp;iterator, &amp;pointer) {
		do_something(pointer);
	}
}</pre> <h2>RETURN VALUES</h2>
<p>This macro has no return value.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_array_init/">ck_array_init</a>(3), <a href="/docs/linux/man/3-ck_array_commit/">ck_array_commit</a>(3), <a href="/docs/linux/man/3-ck_array_put/">ck_array_put</a>(3), <a href="/docs/linux/man/3-ck_array_put_unique/">ck_array_put_unique</a>(3), <a href="/docs/linux/man/3-ck_array_remove/">ck_array_remove</a>(3), <a href="/docs/linux/man/3-ck_array_deinit/">ck_array_deinit</a>(3) <a href="/docs/linux/man/3-ck_array_length/">ck_array_length</a>(3), <a href="/docs/linux/man/3-ck_array_buffer/">ck_array_buffer</a>(3), <a href="/docs/linux/man/3-ck_array_initialized/">ck_array_initialized</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
