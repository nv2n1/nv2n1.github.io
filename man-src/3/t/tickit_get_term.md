---
title: "tickit_get_term(3)"
name: "tickit_get_term"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_get_term/"
description: "tickit_get_term – obtain the terminal from the toplevel instance"
---

<p>tickit_get_term – obtain the terminal from the toplevel instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitTerm *tickit_get_term(Tickit *t);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_get_term</b>() obtains the terminal instance associated with the toplevel instance, creating it first if necessary. Once created, repeated calls to this function will return the same terminal.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_get_term</b>() returns a terminal instance pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
