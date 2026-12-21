---
title: "unlockpt(3)"
name: "unlockpt"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unlockpt/"
description: "unlockpt – unlock a pseudoterminal master/slave pair"
---

<p>unlockpt – unlock a pseudoterminal master/slave pair</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _XOPEN_SOURCE
#include &lt;stdlib.h&gt;
int unlockpt(int fd);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>unlockpt():</p><pre><code>    Since glibc 2.24:
        _XOPEN_SOURCE &gt;= 500
    glibc 2.23 and earlier:
        _XOPEN_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>unlockpt</b>() function unlocks the slave pseudoterminal device corresponding to the master pseudoterminal referred to by the file descriptor <i>fd</i>.</p>
<p><b>unlockpt</b>() should be called before opening the slave side of a pseudoterminal.</p> <h2>RETURN VALUE</h2>
<p>When successful, <b>unlockpt</b>() returns 0. Otherwise, it returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The <i>fd</i> argument is not a file descriptor open for writing.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The <i>fd</i> argument is not associated with a master pseudoterminal.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>unlockpt ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-grantpt/">grantpt</a></b>(3), <b><a href="/docs/linux/man/3-posix_openpt/">posix_openpt</a></b>(3), <b><a href="/docs/linux/man/3-ptsname/">ptsname</a></b>(3), <b><a href="/docs/linux/man/4-pts/">pts</a></b>(4), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7)</p>
