---
title: "tickit_renderbuffer_new(3)"
name: "tickit_renderbuffer_new"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_new/"
description: "tickit_renderbuffer_new – create a new render buffer instance"
---

<p>tickit_renderbuffer_new – create a new render buffer instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitRenderBuffer *tickit_renderbuffer_new(int lines, int cols);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_new</b>() creates a new <b>TickitRenderBuffer</b> instance of the given size. Once constructed, the size is fixed. Initially it has a clipping region covering the entire area, a zero translation offset, no applied masks, no stored pen and no virtual cursor position. It can be reset back to this state at any time by calling <b>tickit_renderbuffer_reset</b>(3).</p>
<p>The reference count of a newly-constructed render buffer instance will be one. This can be incremented or decremented using <b>tickit_renderbuffer_ref</b>(3) and <b>tickit_renderbuffer_unref</b>(3). When its reference count reaches zero it is destroyed.</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_renderbuffer_new</b>() returns a pointer to the new instance.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_text</b>(3), <b>tickit_renderbuffer_blit</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
