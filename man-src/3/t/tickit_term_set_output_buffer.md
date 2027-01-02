---
title: "tickit_term_set_output_buffer(3)"
name: "tickit_term_set_output_buffer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_set_output_buffer/"
description: "tickit_term_set_output_buffer – define a terminal output buffer"
---

<p>tickit_term_set_output_buffer – define a terminal output buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_set_output_buffer(TickitTerm *tt, size_t len);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_set_output_buffer</b>() sets up an output buffer of the given size, to store output bytes pending being written to the output file descriptor, or using the output function. The value 0 may be given to indicate that no buffer should be used. This buffer is not directly accessible.</p>
<p>If a buffer is defined, then none of the drawing functions will immediately create output either to the file descriptor or the output function. Instead, they will append into the buffer, to be flushed by calling <b>tickit_term_flush</b>(3). If the buffer fills completely as a result of being written to by a drawing function, it will be flushed to the appropriate output method.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_set_output_buffer</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term_flush</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
