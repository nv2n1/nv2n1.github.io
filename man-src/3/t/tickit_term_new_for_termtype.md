---
title: "tickit_term_new_for_termtype(3)"
name: "tickit_term_new_for_termtype"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_new_for_termtype/"
description: "tickit_term_new – create a new terminal instance"
---

<p>tickit_term_new – create a new terminal instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitTerm *tickit_term_new(void);
TickitTerm *tickit_term_new_for_termtype(const char *termtype);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p>These functions are now discouraged. Applications should use <b>tickit_term_build</b>(3) instead.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
