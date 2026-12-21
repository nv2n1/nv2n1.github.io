---

title: "gsignal(3)"
name: "gsignal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gsignal/"
description: "gsignal, ssignal – software signal facility"
---

<p>gsignal, ssignal – software signal facility</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
typedef typeof(void (int))  *sighandler_t;
[[deprecated]] int gsignal(int signum);
[[deprecated]] sighandler_t ssignal(int signum, sighandler_t action);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>gsignal(), ssignal():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Don't use these functions under Linux. Due to a historical mistake, under Linux these functions are aliases for <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3) and <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), respectively.</p>
<p>Elsewhere, on System V-like systems, these functions implement software signaling, entirely independent of the classical <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2) and <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) functions. The function <b>ssignal</b>() defines the action to take when the software signal with number <i>signum</i> is raised using the function <b>gsignal</b>(), and returns the previous such action or <b>SIG_DFL</b>. The function <b>gsignal</b>() does the following: if no action (or the action <b>SIG_DFL</b>) was specified for <i>signum</i>, then it does nothing and returns 0. If the action <b>SIG_IGN</b> was specified for <i>signum</i>, then it does nothing and returns 1. Otherwise, it resets the action to <b>SIG_DFL</b> and calls the action function with argument <i>signum</i>, and returns the value returned by that function. The range of possible values <i>signum</i> varies (often 1–15 or 1–17).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gsignal ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr> <tr> <td>ssignal ()</td> <td>Thread safety</td> <td>MT-Safe sigintr</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>AIX, DG/UX, HP-UX, SCO, Solaris, Tru64. They are called obsolete under most of these systems, and are broken under glibc. Some systems also have <b>gsignal_r</b>() and <b>ssignal_r</b>().</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-kill/">kill</a></b>(2), <b><a href="/docs/linux/man/2-signal/">signal</a></b>(2), <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3)</p>
