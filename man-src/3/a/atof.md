---

title: "atof(3)"
name: "atof"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atof/"
description: "atof – convert a string to a double"
---

<p>atof – convert a string to a double</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
double atof(const char *nptr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>atof</b>() function converts the initial portion of the string pointed to by <i>nptr</i> to <i>double</i>. The behavior is the same as</p>

<pre>strtod(nptr, NULL);
</pre><p>except that <b>atof</b>() does not detect errors.</p> <h2>RETURN VALUE</h2>
<p>The converted value.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>atof ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, C99, SVr4, 4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-atoi/">atoi</a></b>(3), <b><a href="/docs/linux/man/3-atol/">atol</a></b>(3), <b><a href="/docs/linux/man/3-strfromd/">strfromd</a></b>(3), <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3), <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3), <b><a href="/docs/linux/man/3-strtoul/">strtoul</a></b>(3)</p>
