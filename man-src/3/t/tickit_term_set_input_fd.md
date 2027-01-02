---
title: "tickit_term_set_input_fd(3)"
name: "tickit_term_set_input_fd"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_set_input_fd/"
description: "tickit_term_set_input_fd, tickit_term_get_input_fd – manage terminal input"
---

<p>tickit_term_set_input_fd, tickit_term_get_input_fd – manage terminal input</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_term_set_input_fd(TickitTerm *tt, int fd);
int tickit_term_get_input_fd(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_set_input_fd</b>() is discouraged and should not be used by applications. See instead the <i>open</i> and <i>input_fd</i> fields of the <b>TickitTermBuilder</b> struct to <b>tickit_term_build</b>(3).</p>
<p><b>tickit_term_get_input_fd</b>() returns the currently associated input file descriptor, or -1 if none has been set.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_get_input_fd</b>() returns a file descriptor or -1.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
