---
title: "tickit_term_get_drivername(3)"
name: "tickit_term_get_drivername"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_term_get_drivername/"
description: "tickit_term_get_drivername – returns the terminal driver name"
---

<p>tickit_term_get_drivername – returns the terminal driver name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
const char *tickit_term_get_drivername(TickitTerm *tt);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_term_get_drivername</b>() returns the string name of the driver for this terminal type. It will be &quot;xterm&quot;<b> for terminal types supported by the xterm driver, or &quot;terminfo&quot;</b> for others which are supported instead by the terminfo driver. The returned value points directly into the buffer allocated by the <i>TickitTerm</i> instance itself; this buffer must not be modified or freed.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_term_get_drivername</b>() returns a string buffer pointer.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term_build</b>(3), <b>tickit_term</b>(7), <b>tickit</b>(7)</p>
