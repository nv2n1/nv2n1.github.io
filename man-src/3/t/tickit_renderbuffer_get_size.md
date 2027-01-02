---
title: "tickit_renderbuffer_get_size(3)"
name: "tickit_renderbuffer_get_size"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_get_size/"
description: "tickit_renderbuffer_get_size – return the size of a render buffer"
---

<p>tickit_renderbuffer_get_size – return the size of a render buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_get_size(const TickitRenderBuffer *rb, int *lines, int *cols);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_get_size</b>() sets the integers pointed to by <i>lines</i> and <i>cols</i>, if not <b>NULL</b>, to the size of the render buffer's content area.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_renderbuffer_get_size</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
