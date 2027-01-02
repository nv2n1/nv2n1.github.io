---
title: "tickit_term_set_output_func(3)"
name: "tickit_term_set_output_func"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_set_output_func/"
description: "tickit_term_set_output_func – manage terminal output via a callback function"
---

<p>tickit_term_set_output_func – manage terminal output via a callback function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
typedef void TickitTermOutputFunc(TickitTerm *tt, const char *bytes,
    size_t len, void *user);
void tickit_term_set_output_func(TickitTerm *tt,
    TickitTermOutputFunc *fn, void *user);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p>This function is now discouraged. Applications should use <b>tickit_term_build</b>(3) instead.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_set_output_func</b>() returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term_print</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
