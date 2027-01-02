---
title: "tickit_get_rootwin(3)"
name: "tickit_get_rootwin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_get_rootwin/"
description: "tickit_get_rootwin – obtain the root window from the toplevel instance"
---

<p>tickit_get_rootwin – obtain the root window from the toplevel instance</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
TickitWindow *tickit_get_rootwin(Tickit *t);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_get_rootwin</b>() obtains the root window instance associated with the toplevel instance, creating it first if necessary. Once created, repeated calls to this function will return the same window.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_get_rootwin</b>() returns a window instance pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_new_stdio</b>(3), <b>tickit_window</b>(7), <b>tickit</b>(7)</p>
