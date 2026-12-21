---

title: "dysize(3)"
name: "dysize"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dysize/"
description: "dysize – get number of days for a given year"
---

<p>dysize – get number of days for a given year</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;time.h&gt;
int dysize(int year);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>dysize():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The function returns 365 for a normal year and 366 for a leap year. The calculation for leap year is based on:</p>

<pre>(year) %4 == 0 &amp;&amp; ((year) %100 != 0 || (year) %400 == 0)
</pre><p>The formula is defined in the macro <i>__isleap(year)</i> also found in <i>&lt;time.h&gt;</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>dysize ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SunOS 4.x.</p>
<p>This is a compatibility function only. Don't use it in new programs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</p>
