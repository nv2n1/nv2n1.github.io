---
title: "tickit_renderbuffer_setpen(3)"
name: "tickit_renderbuffer_setpen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_setpen/"
description: "tickit_renderbuffer_setpen – change the stored rendering pen"
---

<p>tickit_renderbuffer_setpen – change the stored rendering pen</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_setpen(TickitRenderBuffer *rb, const TickitPen *pen);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_setpen</b>() changes the attributes of the stored pen in the buffer to those in the given <b>TickitPen</b>() instance, removing any that are not present in <i>pen</i>. The instance passed in the <i>pen</i> argument is not stored by the render buffer, nor is it modified by it.</p>
<p>If there is a stored pen in the previous stack level, then the attributes in that pen will be merged into the current one, before the passed one is applied. In effect, the actual pen used by drawing functions is merged from the pen argument passed to <b>tickit_renderbuffer_setpen</b>(), and the combined stored pen from the previous stack level (which was itself merged from the pen argument and the stored pen of the stack level below that, and so on).</p> <h2>RETURN VALUE</h2>
<p>This function returns nothing.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_text</b>(3), <b>tickit_renderbuffer_save</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
