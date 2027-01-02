---
title: "tickit_term_flush(3)"
name: "tickit_term_flush"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_flush/"
description: "tickit_term_flush – flush the terminal output buffer"
---

<p>tickit_term_flush – flush the terminal output buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_flush(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_flush</b>() flushes any data pending in the output buffer to the terminal, either by calling the output function by <b><a href="/docs/linux/man/3-write/">write</a></b>(3) on the output file descriptor. If there is no pending data then this function does nothing.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_flush</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_set_output_buffer</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
