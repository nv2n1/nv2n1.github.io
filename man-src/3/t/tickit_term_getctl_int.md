---
title: "tickit_term_getctl_int(3)"
name: "tickit_term_getctl_int"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_getctl_int/"
description: "tickit_term_setctl_int, tickit_term_setctl_str – set an integer or string terminal control"
---

<p>tickit_term_setctl_int, tickit_term_setctl_str – set an integer or string terminal control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
bool tickit_term_getctl_int(TickitTerm *tt, TickitTermCtl ctl, int *value);
bool tickit_term_setctl_int(TickitTerm *tt, TickitTermCtl ctl, int value);
bool tickit_term_setctl_str(TickitTerm *tt, TickitTermCtl ctl, const char *value);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_setctl_int</b>() performs a terminal control operation, setting the value of a numeric terminal control option. <b>tickit_term_setctl_str</b>() sets the value of a string terminal control option. <b>tickit_term_getctl_int</b>() obtains the value of a terminal control setting.</p>
<p>For the list of possible <b>TickitTermCtl</b> values and their meanings, see <b>tickit_term</b>(7).</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_getctl_int</b>() returns a true value if it recognised the requested control and managed to return the current value of it; false if not. <b>tickit_term_setctl_int</b>() and <b>tickit_term_setctl_str</b>() return a true value if it recognised the requested control and managed to request the terminal to change it; false if not.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
