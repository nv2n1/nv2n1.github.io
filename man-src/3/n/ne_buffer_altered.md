---
title: "ne_buffer_altered(3)"
name: "ne_buffer_altered"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_buffer_altered/"
description: "ne_buffer_clear, ne_buffer_grow, ne_buffer_altered – clear, grow, or mark as altered a string buffer"
---

<p>ne_buffer_clear, ne_buffer_grow, ne_buffer_altered – clear, grow, or mark as altered a string buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
void ne_buffer_clear(ne_buffer *buf);
void ne_buffer_altered(ne_buffer *buf);
void ne_buffer_grow(ne_buffer *buf, size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_buffer_clear</b> function sets the string stored in <i>buf</i> to be the empty string (&quot;&quot;).</p>
<p>The <b>ne_buffer_altered</b> function must be used after the string stored in the buffer <i>buf</i> is modified by directly rather than using <b><a href="/docs/linux/man/3-ne_buffer_append/">ne_buffer_append</a></b>(3), <b><a href="/docs/linux/man/3-ne_buffer_zappend/">ne_buffer_zappend</a></b>(3) or <b><a href="/docs/linux/man/3-ne_buffer_concat/">ne_buffer_concat</a></b>(3).</p>
<p>The <b>ne_buffer_grow</b> function ensures that at least <i>size</i> bytes are allocated for the string; this can be used if a large amount of data is going to be appended to the buffer and may result in more efficient memory allocation.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
