---
title: "tickit_pen_unref(3)"
name: "tickit_pen_unref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_pen_unref/"
description: "tickit_pen_ref, tickit_pen_unref – adjust the refcount of a pen"
---

<p>tickit_pen_ref, tickit_pen_unref – adjust the refcount of a pen</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitPen *tickit_pen_ref(TickitPen *pen);
void tickit_pen_unref(TickitPen *pen);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_pen_ref</b>() increments the stored refcount of the given pen instance by one. It returns the pointer argument itself, so it is useful for chaining.</p>
<p><b>tickit_pen_unref</b>() decrements the stored refcount of the given pen instance by one. If the refcount drops to zero, the instance is destroyed. This will release any resources controlled by it and unbind all the bound event handlers, causing handlers to be invoked with the <b>TICKIT_EV_DESTROY</b> flag if appropriate.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_pen_ref</b>() returns a pen instance pointer. <b>tickit_pen_unref</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_pen_new</b>(3), <b>tickit_pen</b>(7), <b>tickit</b>(7)</p>
