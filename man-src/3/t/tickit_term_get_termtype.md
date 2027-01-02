---
title: "tickit_term_get_termtype(3)"
name: "tickit_term_get_termtype"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_get_termtype/"
description: "tickit_term_get_termtype – returns the terminal type"
---

<p>tickit_term_get_termtype – returns the terminal type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
const char *tickit_term_get_termtype(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_get_termtype</b>() returns the string name of the type of the terminal. This is the string that set in the <b>TickitTermBuilder</b> struct to <b>tickit_term_build</b>(3), or was fetched from the <b>TERM</b> environment variable. The returned value points directly into the buffer allocated by the <i>TickitTerm</i> instance itself; this buffer must not be modified or freed.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_get_termtype</b>() returns a string buffer pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
