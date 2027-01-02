---
title: "tickit_renderbuffer_unref(3)"
name: "tickit_renderbuffer_unref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_unref/"
description: "tickit_renderbuffer_ref, tickit_renderbuffer_unref – adjust the refcount of a render buffer"
---

<p>tickit_renderbuffer_ref, tickit_renderbuffer_unref – adjust the refcount of a render buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitRenderBuffer *tickit_renderbuffer_ref(TickitRenderBuffer *rb);
void tickit_renderbuffer_unref(TickitRenderBuffer *rb);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_ref</b>() increments the stored refcount of the given render buffer instance by one. It returns the pointer argument itself, so it is useful for chaining.</p>
<p><b>tickit_renderbuffer_unref</b>() decrements the stored refcount of the given render buffer instance by one. If the refcount drops to zero, the instance is destroyed. This will release any resources controlled by it.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_renderbuffer_ref</b>() returns a render buffer instance pointer. <b>tickit_renderbuffer_unref</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
