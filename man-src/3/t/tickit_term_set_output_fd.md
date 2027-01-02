---
title: "tickit_term_set_output_fd(3)"
name: "tickit_term_set_output_fd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_set_output_fd/"
description: "tickit_term_set_output_fd, tickit_term_get_output_fd – manage terminal output"
---

<p>tickit_term_set_output_fd, tickit_term_get_output_fd – manage terminal output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_set_output_fd(TickitTerm *tt, int fd);
int tickit_term_get_output_fd(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_set_output_fd</b>() is discouraged and should not be used by applications. See instead the <i>open</i> and <i>output_fd</i> fields of the <b>TickitTermBuilder</b> struct to <b>tickit_term_build</b>(3).</p>
<p><b>tickit_term_get_output_fd</b>() returns the currently associated output file descriptor, or -1 if none has been set.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_get_output_fd</b>() returns a file descriptor or -1.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
