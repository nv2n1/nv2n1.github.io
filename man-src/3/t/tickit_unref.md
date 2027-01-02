---
title: "tickit_unref(3)"
name: "tickit_unref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_unref/"
description: "tickit_ref, tickit_unref – adjust the refcount of the toplevel instance"
---

<p>tickit_ref, tickit_unref – adjust the refcount of the toplevel instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
Tickit *tickit_ref(Tickit *t);
void tickit_unref(Tickit *t);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_ref</b>() increments the stored refcount of the given toplevel instance by one. It returns the pointer argument itself, so it is useful for chaining.</p>
<p><b>tickit_unref</b>() decrements the stored refcount of the given toplevel instance by one. If the refcount drops to zero, the instance is destroyed. This will release any resources controlled by it and unbind all pending timer and later callbacks, causing them to be invoked with the <b>TICKIT_EV_DESTROY</b> flag if appropriate. This will also decrement refcount on the terminal and root window instances, which will likely cause them to be destroyed too.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_ref</b>() returns a toplevel instance pointer. <b>tickit_unref</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit</b>(7)</p>
