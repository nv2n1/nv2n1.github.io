---
title: "tickit_renderbuffer_ungoto(3)"
name: "tickit_renderbuffer_ungoto"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_ungoto/"
description: "tickit_renderbuffer_goto, tickit_renderbuffer_ungoto – set or clear the virtual cursor position"
---

<p>tickit_renderbuffer_goto, tickit_renderbuffer_ungoto – set or clear the virtual cursor position</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_goto(TickitRenderBuffer *rb, int line, int col);
void tickit_renderbuffer_ungoto(TickitRenderBuffer *rb);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_goto</b>() sets the virtual cursor position to the given line and column. This does not have to be within the bounds of either the buffer's extent, nor the clipping region. If it is moved outside of the clipping region, then no drawing operations will take effect, but the position will still be updated by these operations to check when it moves into the area of effect once more. This position is affected by the translation offset given by <b>tickit_renderbuffer_translate</b>().</p>
<p><b>tickit_renderbuffer_ungoto</b>() clears the virtual cursor position. After this call, the position is no longer defined, and the cursor-relative output functions will not operate.</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_get_cursorpos</b>(3), <b>tickit_renderbuffer_skip</b>(3), <b>tickit_renderbuffer_text</b>(3), <b>tickit_renderbuffer_erase</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
