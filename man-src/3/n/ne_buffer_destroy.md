---
title: "ne_buffer_destroy(3)"
name: "ne_buffer_destroy"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_buffer_destroy/"
description: "ne_buffer_destroy, ne_buffer_finish – destroy a buffer object"
---

<p>ne_buffer_destroy, ne_buffer_finish – destroy a buffer object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
void ne_buffer_destroy(ne_buffer *buf);
char *ne_buffer_finish(ne_buffer *buf);</code></pre><h2>DESCRIPTION</h2>
<p><b>ne_buffer_destroy</b> frees all memory associated with the buffer. <b>ne_buffer_finish</b> frees the buffer structure, but not the actual string stored in the buffer, which is returned and must be <b>free</b>()d by the caller.</p>
<p>Any use of the buffer object after calling either of these functions gives undefined behaviour.</p> <h2>RETURN VALUE</h2>
<p><b>ne_buffer_finish</b> returns the <b>malloc</b>-allocated string stored in the buffer.</p> <h2>EXAMPLES</h2>
<p>An example use of <b>ne_buffer_finish</b>; the <b>duplicate</b> function returns a string made up of <i>n</i> copies of <i>str</i>:</p>
 <pre>static char *duplicate(int n, const char *str)
{
  ne_buffer *buf = ne_buffer_create();
  while (n--) {
    ne_buffer_zappend(buf, str);
  }
  return ne_buffer_finish(buf);
}</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_buffer/">ne_buffer</a></b>(3), <b><a href="/docs/linux/man/3-ne_buffer_create/">ne_buffer_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_buffer_zappend/">ne_buffer_zappend</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
