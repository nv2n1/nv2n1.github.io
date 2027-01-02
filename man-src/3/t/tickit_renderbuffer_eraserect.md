---
title: "tickit_renderbuffer_eraserect(3)"
name: "tickit_renderbuffer_eraserect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_eraserect/"
description: "tickit_renderbuffer_eraserect, tickit_renderbuffer_clear – erase large areas"
---

<p>tickit_renderbuffer_eraserect, tickit_renderbuffer_clear – erase large areas</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_eraserect(TickitRenderBuffer *rb,
         TickitRect *rect);
void tickit_renderbuffer_clear(TickitRenderBuffer *rb);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_eraserect</b>() creates erase regions for every line in <i>rect</i> within the buffer, set to the current pen.</p>
<p><b>tickit_renderbuffer_clear</b>() erases the entire buffer area within the current clipping region and masks, setting it all to be erase regions with the current pen.</p>
<p>Neither of these functions use or update the virtual cursor.</p> <h2>RETURN VALUE</h2>
<p>These functions return nothing</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_blit</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
