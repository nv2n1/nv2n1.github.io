---
title: "tickit_term_unref(3)"
name: "tickit_term_unref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_unref/"
description: "tickit_term_ref, tickit_term_unref – adjust the refcount of a terminal"
---

<p>tickit_term_ref, tickit_term_unref – adjust the refcount of a terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitTerm *tickit_term_ref(TickitTerm *tt);
void tickit_term_unref(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_ref</b>() increments the stored refcount of the given terminal instance by one. It returns the pointer argument itself, so it is useful for chaining.</p>
<p><b>tickit_term_unref</b>() decrements the stored refcount of the given terminal instance by one. If the refcount drops to zero, the instance is destroyed. This will release any resources controlled by it and unbind all the bound event handlers, causing handlers to be invoked with the <b>TICKIT_EV_DESTROY</b> flag if appropriate. It will not close any filehandles associated with the instance.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_ref</b>() returns a terminal instance pointer. <b>tickit_term_unref</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
