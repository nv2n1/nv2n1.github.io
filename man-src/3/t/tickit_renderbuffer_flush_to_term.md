---
title: "tickit_renderbuffer_flush_to_term(3)"
name: "tickit_renderbuffer_flush_to_term"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_renderbuffer_flush_to_term/"
description: "tickit_renderbuffer_flush_to_term – output buffer contents to the terminal"
---

<p>tickit_renderbuffer_flush_to_term – output buffer contents to the terminal</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_renderbuffer_flush_to_term(TickitRenderBuffer *rb, TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_renderbuffer_flush_to_term</b>() outputs the entire stored state in the buffer to the terminal, then resets the buffer back to its initial state. Stored content is output in a strictly top-to-bottom, left-to-right order, ensuring a minimal amount of cursor movement for efficiency, and helping to reduce output flicker on the terminal display.</p> <h2>RETURN VALUE</h2>
<p>This function returns nothing.</p> <h2>SEE ALSO</h2>
<p><b>tickit_renderbuffer_new</b>(3), <b>tickit_renderbuffer_reset</b>(3), <b>tickit_renderbuffer</b>(7), <b>tickit</b>(7)</p>
