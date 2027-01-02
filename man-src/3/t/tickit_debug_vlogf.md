---
title: "tickit_debug_vlogf(3)"
name: "tickit_debug_vlogf"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_debug_vlogf/"
description: "tickit_debug_logf, tickit_debug_vlogf – emit debugging log messages"
---

<p>tickit_debug_logf, tickit_debug_vlogf – emit debugging log messages</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
void tickit_debug_logf(const char *flag,
          const char *fmt, ...);
void tickit_debug_vlogf(const char *flag,
          const char *fmt, va_list args);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_debug_logf</b>() emits a debug logging message, by creating a string using the given format string and argument list in the style of <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3). If the requested message flag is enabled, this will be appended to the log output along with a timestamp and the name of the flag itself.</p>
<p><b>tickit_debug_vlogf</b>() works analogously, except that it takes a single <i>va_list</i> for the arguments to format.</p> <h2>RETURN VALUE</h2>
<p>These functions return no value.</p> <h2>SEE ALSO</h2>
<p><b>tickit_debug</b>(7), <b>tickit</b>(7)</p>
