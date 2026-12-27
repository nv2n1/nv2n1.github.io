---
title: "ne_buffer(3)"
name: "ne_buffer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_buffer/"
description: "ne_buffer – string buffer handling"
---

<p>ne_buffer – string buffer handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
typedef struct {
    char *data;
    size_t used;
    size_t length;
} ne_buffer;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_buffer</b> type represents an expandable memory buffer for holding NUL-terminated strings. The <i>data</i> field points to the beginning of the string, the length of which is given by the <i>used</i> field. The current size of memory allocated is given by the <i>length</i> field. It is not recommended that the fields of a buffer are manipulated directly. The <i>data</i> pointer may change when the buffer is modified.</p>
<p>A buffer is created using <b><a href="/docs/linux/man/3-ne_buffer_create/">ne_buffer_create</a></b>(3) or <b><a href="/docs/linux/man/3-ne_buffer_ncreate/">ne_buffer_ncreate</a></b>(3), and destroyed using <b><a href="/docs/linux/man/3-ne_buffer_destroy/">ne_buffer_destroy</a></b>(3) or <b><a href="/docs/linux/man/3-ne_buffer_finish/">ne_buffer_finish</a></b>(3). The functions <b><a href="/docs/linux/man/3-ne_buffer_append/">ne_buffer_append</a></b>(3), <b><a href="/docs/linux/man/3-ne_buffer_zappend/">ne_buffer_zappend</a></b>(3) and <b><a href="/docs/linux/man/3-ne_buffer_concat/">ne_buffer_concat</a></b>(3) are used to append data to a buffer.</p>
<p>If the string referenced by the <i>data</i> pointer is modified directly (rather than using one of the functions listed above), <b>ne_buffer_altered</b> must be called.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
