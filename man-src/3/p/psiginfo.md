---
title: "psiginfo(3)"
name: "psiginfo"
section: "3"
letter: "p"
url: "/docs/linux/man/3-psiginfo/"
description: "psignal, psiginfo – print signal description"
---

<p>psignal, psiginfo – print signal description</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;signal.h&gt;
void psignal(int sig, const char *s);
void psiginfo(const siginfo_t *pinfo, const char *s);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>psignal():</p><pre><code>    Since glibc 2.19:
            _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><p>psiginfo():</p><pre><code>    _POSIX_C_SOURCE &gt;= 200809L</code></pre><h2>DESCRIPTION</h2>
<p>The <b>psignal</b>() function displays a message on <i>stderr</i> consisting of the string <i>s</i>, a colon, a space, a string describing the signal number <i>sig</i>, and a trailing newline. If the string <i>s</i> is NULL or empty, the colon and space are omitted. If <i>sig</i> is invalid, the message displayed will indicate an unknown signal.</p>
<p>The <b>psiginfo</b>() function is like <b>psignal</b>(), except that it displays information about the signal described by <i>pinfo</i>, which should point to a valid <i>siginfo_t</i> structure. As well as the signal description, <b>psiginfo</b>() displays information about the origin of the signal, and other information relevant to the signal (e.g., the relevant memory address for hardware-generated signals, the child process ID for <b>SIGCHLD</b>, and the user ID and process ID of the sender, for signals set using <b><a href="/docs/linux/man/2-kill/">kill</a></b>(2) or <b><a href="/docs/linux/man/3-sigqueue/">sigqueue</a></b>(3)).</p> <h2>RETURN VALUE</h2>
<p>The <b>psignal</b>() and <b>psiginfo</b>() functions return no value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>psignal (), psiginfo ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.10. POSIX.1-2008, 4.3BSD.</p> <h2>BUGS</h2>
<p>Up to glibc 2.12, <b>psiginfo</b>() had the following bugs:</p>
<dl> 
<dt>•</dt> 
<dd>In some circumstances, a trailing newline is not printed.</dd> 
<dt>•</dt> 
<dd>Additional details are not displayed for real-time signals.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/3-perror/">perror</a></b>(3), <b><a href="/docs/linux/man/3-strsignal/">strsignal</a></b>(3), <b><a href="/docs/linux/man/7-signal/">signal</a></b>(7)</p>
