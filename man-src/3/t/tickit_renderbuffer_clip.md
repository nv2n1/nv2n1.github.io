---
title: "tickit_renderbuffer_clip(3)"
name: "tickit_renderbuffer_clip"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_clip/"
description: "tickit_renderbuffer_clip, tickit_renderbuffer_mask – restrict the drawing area of output functions"
---

<p>tickit_renderbuffer_clip, tickit_renderbuffer_mask – restrict the drawing area of output functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_clip(TickitRenderBuffer *rb, TickitRect *rect);
void tickit_renderbuffer_mask(TickitRenderBuffer *rb, TickitRect *mask);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_clip</b>() restricts the clipping rectangle to the limits given, within the existing limits already set. This function cannot make the clipping region larger than it already was.</p>
<p><b>tickit_renderbuffer_mask</b>() applies a rectangular mask within the clipping region, masking off extra cells that can no longer be modified by the output functions. Unlike <b>tickit_renderbuffer_clip</b>() these regions can be arbitrarily positioned and discontinuous; each new call adds another masking region, rather than affecting the existing ones.</p>
<p>To undo the effects of any of these functions, they should be used within nested pairs of calls to <b>tickit_renderbuffer_save</b>(3) and <b>tickit_renderbuffer_restore</b>(3). Both functions only affect the subsequent drawing operations; they do not affect existing stored content, nor the behaviour of <b>tickit_renderbuffer_flush_to_term</b>(3).</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_translate</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
