---
title: "tickit_renderbuffer_copyrect(3)"
name: "tickit_renderbuffer_copyrect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_copyrect/"
description: "tickit_renderbuffer_copyrect, tickit_renderbuffer_moverect – copy or move a rectangular region of a buffer"
---

<p>tickit_renderbuffer_copyrect, tickit_renderbuffer_moverect – copy or move a rectangular region of a buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_copyrect(TickitRenderBuffer *rb,
        const TickitRect *dest, const TickitRect *src);
void tickit_renderbuffer_moverect(TickitRenderBuffer *rb,
        const TickitRect *dest, const TickitRect *src);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_copyrect</b>() copies the rectangular region in the buffer from the rectangle given by <i>src</i> into the location given by <i>dest</i>.</p>
<p><b>tickit_renderbuffer_moverect</b>() moves content in the rectangular region in the buffer given by <i>src</i> into the location given by <i>dest</i>, resetting the region migrated out from back to the skip state.</p>
<p>In each case, the two regions may overlap. These functions will also copy cells in skip state; that is, cells set to skip in the source region are set to skip in the destination.</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
