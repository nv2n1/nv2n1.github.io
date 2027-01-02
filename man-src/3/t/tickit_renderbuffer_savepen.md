---
title: "tickit_renderbuffer_savepen(3)"
name: "tickit_renderbuffer_savepen"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_savepen/"
description: "tickit_renderbuffer_save, tickit_renderbuffer_restore, tickit_renderbuffer_savepen – save and restore auxiliary state"
---

<p>tickit_renderbuffer_save, tickit_renderbuffer_restore, tickit_renderbuffer_savepen – save and restore auxiliary state</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_save(TickitRenderBuffer *rb);
void tickit_renderbuffer_restore(TickitRenderBuffer *rb);
void tickit_renderbuffer_savepen(TickitRenderBuffer *rb);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_save</b>() pushes a new entry to the buffer's saved state stack. This will capture the current values of the auxiliary state, which can be later restored using <b>tickit_renderbuffer_restore</b>().</p>
<p><b>tickit_renderbuffer_restore</b>() pops the most recent entry on the buffer's saved state stack and reverts the values of the auxiliary state back to the saved values.</p>
<p><b>tickit_renderbuffer_savepen</b>() pushes a new entry to the stack containing just the current pen value. When it is restored, it will only restore the pen; the other attributes will be unaffected.</p> <h2>AUXILIARY STATE</h2>
<p>The state saved and restored by these functions is:</p>
<ul> <li>the virtual cursor position</li> <li>the translation offset</li> <li>the clipping rectangle</li> <li>the current pen</li> <li>the set of masked regions</li>
</ul>
<p>The pending content is not part of the state stack. It is intended that the state stack be used to help implement recursive drawing operations within the application, by dividing it into separate independent areas; allowing the state to be saved and restored between component parts.</p> <h2>RETURN VALUE</h2>
<p>None of these functions return a value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_reset</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
