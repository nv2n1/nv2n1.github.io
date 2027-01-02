---
title: "tickit_renderbuffer_translate(3)"
name: "tickit_renderbuffer_translate"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_translate/"
description: "tickit_renderbuffer_translate – move the base of output functions"
---

<p>tickit_renderbuffer_translate – move the base of output functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_translate(TickitRenderBuffer *rb, int downward, int rightward);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_translate</b>() applies a translation to the co-ordinate system used by <b>tickit_renderbuffer_goto</b>(3) and the <b>_at</b>-suffixed absolute-position drawing functions, and returned by <b>tickit_renderbuffer_get_cursorpos</b>(3).</p>
<p>To undo the effects of any of this functions, it should be used within nested pairs of calls to <b>tickit_renderbuffer_save</b>(3) and <b>tickit_renderbuffer_restore</b>(3). This function only affects the subsequent drawing operations; it do not affect existing stored content, nor the behaviour of <b>tickit_renderbuffer_flush_to_term</b>(3).</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_clip</b>(3), <b>tickit_renderbuffer_mask</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
