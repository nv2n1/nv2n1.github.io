---
title: "tickit_renderbuffer_reset(3)"
name: "tickit_renderbuffer_reset"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_reset/"
description: "tickit_renderbuffer_reset – revert a render buffer back to initial state"
---

<p>tickit_renderbuffer_reset – revert a render buffer back to initial state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_reset(TickitRenderBuffer *rb);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_reset</b>() resets the render buffer back to its initial state. The pending content is erased, and all the cells are set back to the skipped state. The virtual cursor position is unset, the translation offset set back to zero, the clipping region set to the entire buffer and the pen removed if set. Also the saved state stack is cleared.</p>
<p>Any memory allocated for the storage of strings by the <b>tickit_renderbuffer_text</b> family of functions is also released by this function.</p> <h2>RETURN VALUE</h2>
<p>This function returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_save</b>(3), <b>tickit_renderbuffer_restore</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
