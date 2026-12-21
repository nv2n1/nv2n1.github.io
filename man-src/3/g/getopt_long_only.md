---

title: "getopt_long_only(3)"
name: "getopt_long_only"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt_long_only/"
description: "getopt_long_only – parse long command-line options"
---

<p>getopt_long_only – parse long command-line options</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#define _GNU_SOURCE
#include &lt;getopt.h&gt;
int getopt_long_only(int argc, char *argv[],
           const char *optstring,
           const struct option *longopts, int *longindex);</code></pre><h2>DESCRIPTION</h2>
<p><b>getopt_long_only</b>() is like <b><a href="/docs/linux/man/3-getopt_long/">getopt_long</a></b>(3), but '-' as well as &quot;--&quot; can indicate a long option. If an option that starts with '-' (not &quot;--&quot;) doesn't match a long option, but does match a short option, it is parsed as a short option instead.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getopt_long_only ()</td> <td>Thread safety</td> <td>MT-Unsafe race:getopt env</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-getopt/">getopt</a></b>(1), <b><a href="/docs/linux/man/3-getopt/">getopt</a></b>(3), <b><a href="/docs/linux/man/3-getopt_long/">getopt_long</a></b>(3), <b><a href="/docs/linux/man/3-getsubopt/">getsubopt</a></b>(3)</p>
