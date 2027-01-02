---
title: "tickit_debug_init(3)"
name: "tickit_debug_init"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_debug_init/"
description: "tickit_debug_init – initialise the debugging system"
---

<p>tickit_debug_init – initialise the debugging system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_debug_init(void);
bool tickit_debug_enabled;</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_debug_init</b>() initialises the <i>libtickit</i> debugging system. It reads the values of the environment variables and sets up the output filehandle, if enabled. It also has a side-effect on the value of the <i>tickit_debug_enabled</i> global variable, setting it to the correct value. Applications that wish to read this variable to control their output of debugging messages may wish to call this function on startup, to ensure it takes the correct value.</p>
<p><b>tickit_debug_init</b>() is guarded internally so that it is safe to call multiple times; there is no downside to opportunistically invoking it on startup anyway, even if some other part of the application may also have done so.</p> <h2>RETURN VALUE</h2>
<p>This function returns no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_debug_logf</b>(3), <b>tickit_debug</b>(7), <b>tickit</b>(7)</p>
