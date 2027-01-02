---
title: "tickit_renderbuffer_skiprect(3)"
name: "tickit_renderbuffer_skiprect"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_skiprect/"
description: "tickit_renderbuffer_skip, tickit_renderbuffer_skip_at, tickit_renderbuffer_skip_to – create skip regions"
---

<p>tickit_renderbuffer_skip, tickit_renderbuffer_skip_at, tickit_renderbuffer_skip_to – create skip regions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_skip(TickitRenderBuffer *rb,
         int cols);
void tickit_renderbuffer_skip_to(TickitRenderBuffer *rb,
         int col);
void tickit_renderbuffer_skip_at(TickitRenderBuffer *rb,
         int line, int col, int cols);
void tickit_renderbuffer_skiprect(TickitRenderBuffer *rb,
         TickitRect *rect);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_skip</b>() creates a skip region that starts at the current virtual cursor position, continuing on for <i>cols</i> cells. <b>tickit_renderbuffer_skip_to</b>() creates a skip region that continues until the given column if the cursor was before that, or has no effect if it was after. Both of these functions will update the virtual cursor position.</p>
<p><b>tickit_renderbuffer_skip_at</b>() creates a skip region at the given position and length. This function does not use or update the virtual cursor position.</p>
<p><b>tickit_renderbuffer_skiprect</b>() creates skip regions for every line in <i>rect</i> within the buffer.</p> <h2>RETURN VALUE</h2>
<p>These functions return nothing</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_blit</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
