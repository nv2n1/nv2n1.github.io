---
title: "tickit_renderbuffer_has_cursorpos(3)"
name: "tickit_renderbuffer_has_cursorpos"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_has_cursorpos/"
description: "tickit_renderbuffer_has_cursorpos, tickit_renderbuffer_get_cursorpos – query the virtual cursor position"
---

<p>tickit_renderbuffer_has_cursorpos, tickit_renderbuffer_get_cursorpos – query the virtual cursor position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_renderbuffer_has_cursorpos(const TickitRenderBuffer *rb);
void tickit_renderbuffer_get_cursorpos(const TickitRenderBuffer *rb, int lines, int cols);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_has_cursorpos</b>() returns a true value if the buffer's virtual cursor position has been set by <b>tickit_renderbuffer_goto</b>(3), or false if it has never been set, or was cleared by <b>tickit_renderbuffer_ungoto</b>(3) or <b>tickit_renderbuffer_reset</b>(3).</p>
<p><b>tickit_renderbuffer_get_cursorpos</b>() retrieves the current position of the virtual cursor, by setting the integers pointed to by <i>line</i> and <i>col</i>, if not NULL. If the virtual cursor position is not set then this function does nothing.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_renderbuffer_has_cursorpos</b>() returns a boolean. <b>tickit_renderbuffer_get_cursorpos</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
