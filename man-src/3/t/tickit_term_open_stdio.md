---
title: "tickit_term_open_stdio(3)"
name: "tickit_term_open_stdio"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_open_stdio/"
description: "tickit_term_open_stdio – create a terminal instance on standard input/output"
---

<p>tickit_term_open_stdio – create a terminal instance on standard input/output</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitTerm *tickit_term_open_stdio(void);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_open_stdio</b>() creates a new <b>TickitTerm</b> instance to represent the standard input and output streams of the process. This function is a convenient shortcut around the common use-case of creating an instance using <b>tickit_term_build</b>(3) with the <i>open</i> field set to <b>TICKIT_OPEN_STDIO</b>, and enabling <b>SIGWINCH</b> support using <b>tickit_term_observe_sigwinch</b>(3).</p> <h2>RETURN VALUE</h2>
<p>If successful, <b>tickit_term_open_stdio</b>() returns a pointer to the new instance. On failure, <b>NULL</b> is returned with <i>errno</i> set to indicate the failure.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term_bind_event</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
