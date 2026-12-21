---
title: "setlogmask(3)"
name: "setlogmask"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setlogmask/"
description: "setlogmask – set log priority mask"
---

<p>setlogmask – set log priority mask</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;syslog.h&gt;
int setlogmask(int mask);</code></pre><h2>DESCRIPTION</h2>
<p>A process has a log priority mask that determines which calls to <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) may be logged. All other calls will be ignored. Logging is enabled for the priorities that have the corresponding bit set in <i>mask</i>. The initial mask is such that logging is enabled for all priorities.</p>
<p>The <b>setlogmask</b>() function sets this logmask for the calling process, and returns the previous mask. If the <i>mask</i> argument is <b>0</b>, the current logmask is not modified.</p>
<p>The eight priorities are <b>LOG_EMERG</b>, <b>LOG_ALERT</b>, <b>LOG_CRIT</b>, <b>LOG_ERR</b>, <b>LOG_WARNING</b>, <b>LOG_NOTICE</b>, <b>LOG_INFO</b>, and <b>LOG_DEBUG</b>. The bit corresponding to a priority <i>p</i> is <i>LOG_MASK(p)</i>. Some systems also provide a macro <i>LOG_UPTO(p)</i> for the mask of all priorities in the above list up to and including <i>p</i>.</p> <h2>RETURN VALUE</h2>
<p>This function returns the previous log priority mask.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>setlogmask ()</td> <td>Thread safety</td> <td>MT-Unsafe race:LogMask</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p>
<p><b>LOG_UPTO</b>() will be included in the next release of the POSIX specification (Issue 8).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-closelog/">closelog</a></b>(3), <b>openlog</b>(3), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3)</p>
