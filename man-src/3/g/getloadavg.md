---

title: "getloadavg(3)"
name: "getloadavg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getloadavg/"
description: "getloadavg – get system load averages"
---

<p>getloadavg – get system load averages</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int getloadavg(double loadavg[], int n);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getloadavg():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    In glibc up to and including 2.19:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getloadavg</b>() function returns the number of processes in the system run queue averaged over various periods of time. Up to <i>n</i> samples are retrieved and assigned to successive elements of <i>loadavg[]</i>. The system imposes a maximum of 3 samples, representing averages over the last 1, 5, and 15 minutes, respectively.</p> <h2>RETURN VALUE</h2>
<p>If the load average was unobtainable, -1 is returned; otherwise, the number of samples actually retrieved is returned.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getloadavg ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>4.3BSD-Reno, Solaris. glibc 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-uptime/">uptime</a></b>(1), <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5)</p>
