---
title: "ne_buffer_ncreate(3)"
name: "ne_buffer_ncreate"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_buffer_ncreate/"
description: "ne_buffer_create, ne_buffer_ncreate – create a string buffer"
---

<p>ne_buffer_create, ne_buffer_ncreate – create a string buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_alloc.h&gt;
ne_buffer *ne_buffer_create(void);
ne_buffer *ne_buffer_ncreate(size_t size);</code></pre><h2>DESCRIPTION</h2>
<p><b>ne_buffer_create</b> creates a new buffer object, with an implementation-defined initial size. <b>ne_buffer_ncreate</b> creates an <b>ne_buffer</b> where the minimum initial size is given in the <i>size</i> parameter. The buffer created will contain the empty string (&quot;&quot;).</p> <h2>RETURN VALUE</h2>
<p>Both functions return a pointer to a new buffer object, and never NULL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_buffer/">ne_buffer</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
