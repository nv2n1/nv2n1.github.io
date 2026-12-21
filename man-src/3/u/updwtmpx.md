---
title: "updwtmpx(3)"
name: "updwtmpx"
section: "3"
letter: "u"
url: "/docs/linux/man/3-updwtmpx/"
description: "updwtmp, logwtmp – append an entry to the wtmp file"
---

<p>updwtmp, logwtmp – append an entry to the wtmp file</p> <h2>LIBRARY</h2>
<p>System utilities library (<i>libutil</i>, <i>-lutil</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;utmp.h&gt;
void updwtmp(const char *wtmp_path, const struct utmp *ut);
void logwtmp(const char *line, const char *user, const char *host);</code></pre><h2>DESCRIPTION</h2>
<p><b>updwtmp</b>() appends the utmp structure <i>ut</i> to the wtmp file.</p>
<p><b>logwtmp</b>() constructs a utmp structure using <i>line</i>, <i>user</i>, <i>host</i>, current time, and current process ID. Then it calls <b>updwtmp</b>() to append the structure to the wtmp file.</p> <h2>FILES</h2>
<dl> 
<dt><i>/var/log/wtmp</i></dt> 
<dd>database of past user logins</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>updwtmp (), logwtmp ()</td> <td>Thread safety</td> <td>MT-Unsafe sig:ALRM timer</td> </tr>
</table> <h2>VERSIONS</h2>
<p>For consistency with the other &quot;utmpx&quot; functions (see <b><a href="/docs/linux/man/3-getutxent/">getutxent</a></b>(3)), glibc provides (since glibc 2.1):</p>

<pre><b>#define _GNU_SOURCE          </b>/* See feature_test_macros(7) */
<b>#include &lt;utmpx.h&gt;</b>
<b>void updwtmpx (const char *</b><i>wtmpx_path</i><b>, const struct utmpx *</b><i>utx</i><b>);</b>
</pre><p>This function performs the same task as <b>updwtmp</b>(), but differs in that it takes a <i>utmpx</i> structure as its last argument.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Solaris, NetBSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getutxent/">getutxent</a></b>(3), <b><a href="/docs/linux/man/5-wtmp/">wtmp</a></b>(5)</p>
