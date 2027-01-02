---
title: "tickit_renderbuffer_erase_to(3)"
name: "tickit_renderbuffer_erase_to"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_erase_to/"
description: "tickit_renderbuffer_erase, tickit_renderbuffer_erase_to, tickit_renderbuffer_erase_at – create erase regions"
---

<p>tickit_renderbuffer_erase, tickit_renderbuffer_erase_to, tickit_renderbuffer_erase_at – create erase regions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_erase(TickitRenderBuffer *rb,
         int cols);
void tickit_renderbuffer_erase_to(TickitRenderBuffer *rb,
         int col);
void tickit_renderbuffer_erase_at(TickitRenderBuffer *rb,
         int line, int col, int cols);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_erase</b>() creates a erase region that starts at the current virtual cursor position, continuing on for <i>cols</i> cells set to the current pen. <b>tickit_renderbuffer_erase_to</b>() creates a erase region that continues until the given column if the cursor was before that, or has no effect if it was after. Both of these functions will update the virtual cursor position.</p>
<p><b>tickit_renderbuffer_erase_at</b>() creates a erase region at the given position and length. This function does not use or update the virtual cursor position.</p> <h2>RETURN VALUE</h2>
<p>These functions return nothing</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_blit</b>(3), <b>tickit_renderbuffer_flush_to_term</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
