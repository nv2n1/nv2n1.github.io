---

title: "ck_bitmap_next(3)"
name: "ck_bitmap_next"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ck_bitmap_next/"
description: "ck_bitmap_next – iterate to the next set bit in bitmap"
---

<p><code>ck_bitmap_next</code> – iterate to the next set bit in bitmap</p> <h2>LIBRARY</h2>
<p>Concurrency Kit (libck, -lck)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ck_bitmap.h&gt;
bool
ck_bitmap_next(ck_bitmap_t *bitmap, ck_bitmap_iterator_t iterator, unsigned int *bit);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>ck_bitmap_next</code>() function will increment the iterator object pointed to by <var>iterator</var> to point to the next set bit in the bitmap. If <code>ck_bitmap_next</code>() returns <code>true</code> then the pointer pointed to by <var>bit</var> is initialized to the number of the current set bit pointed to by the <var>iterator</var> object.</p>
<p>It is expected that <var>iterator</var> has been initialized using the <a href="/docs/linux/man/3-ck_bitmap_iterator_init/">ck_bitmap_iterator_init</a>(3) function.</p> <h2>RETURN VALUES</h2>
<p>If <code>ck_bitmap_next</code>() returns <code>true</code> then the object pointed to by <var>bit</var> contains a set bit. If <code>ck_bitmap_next</code>() returns <code>false</code> then value of the object pointed to by <var>bit</var> is undefined.</p> <h2>ERRORS</h2>
<p>Behavior is undefined if <var>iterator</var> or <var>bitmap</var> are uninitialized.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ck_bitmap_base/">ck_bitmap_base</a>(3), <a href="/docs/linux/man/3-ck_bitmap_size/">ck_bitmap_size</a>(3), <a href="/docs/linux/man/3-ck_bitmap_init/">ck_bitmap_init</a>(3), <a href="/docs/linux/man/3-ck_bitmap_set/">ck_bitmap_set</a>(3), <a href="/docs/linux/man/3-ck_bitmap_reset/">ck_bitmap_reset</a>(3), <a href="/docs/linux/man/3-ck_bitmap_clear/">ck_bitmap_clear</a>(3), <a href="/docs/linux/man/3-ck_bitmap_bits/">ck_bitmap_bits</a>(3), <a href="/docs/linux/man/3-ck_bitmap_buffer/">ck_bitmap_buffer</a>(3), <a href="/docs/linux/man/3-ck_bitmap_iterator_init/">ck_bitmap_iterator_init</a>(3)</p>
<p>Additional information available at http://concurrencykit.org/</p>
