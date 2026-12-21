---

title: "gammal(3)"
name: "gammal"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gammal/"
description: "gamma, gammaf, gammal – (logarithm of the) gamma function"
---

<p>gamma, gammaf, gammal – (logarithm of the) gamma function</p> <h2>LIBRARY</h2>
<p>Math library (<i>libm</i>, <i>-lm</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;math.h&gt;
[[deprecated]] double gamma(double x);
[[deprecated]] float gammaf(float x);
[[deprecated]] long double gammal(long double x);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>gamma():</p><pre><code>    _XOPEN_SOURCE
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><p>gammaf(), gammal():</p><pre><code>    _XOPEN_SOURCE &gt;= 600 || (_XOPEN_SOURCE &amp;&amp; _ISOC99_SOURCE)
        || /* Since glibc 2.19: */ _DEFAULT_SOURCE
        || /* glibc &lt;= 2.19: */ _BSD_SOURCE || _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions are deprecated: instead, use either the <b><a href="/docs/linux/man/3-tgamma/">tgamma</a></b>(3) or the <b><a href="/docs/linux/man/3-lgamma/">lgamma</a></b>(3) functions, as appropriate.</p>
<p>For the definition of the Gamma function, see <b><a href="/docs/linux/man/3-tgamma/">tgamma</a></b>(3).</p> <h3>*BSD version</h3>
<p>The libm in 4.4BSD and some versions of FreeBSD had a <b>gamma</b>() function that computes the Gamma function, as one would expect.</p> <h3>glibc version</h3>
<p>glibc has a <b>gamma</b>() function that is equivalent to <b><a href="/docs/linux/man/3-lgamma/">lgamma</a></b>(3) and computes the natural logarithm of the Gamma function.</p> <h2>RETURN VALUE</h2>
<p>See <b><a href="/docs/linux/man/3-lgamma/">lgamma</a></b>(3).</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/3-lgamma/">lgamma</a></b>(3).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>gamma (), gammaf (), gammal ()</td> <td>Thread safety</td> <td>MT-Unsafe race:signgam</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SVID 2.</p>
<p>Because of historical variations in behavior across systems, this function is not specified in any recent standard.</p>
<p>4.2BSD had a <b>gamma</b>() that computed ln(|Gamma(|<i>x</i>|)|), leaving the sign of Gamma(|<i>x</i>|) in the external integer <i>signgam</i>. In 4.3BSD the name was changed to <b><a href="/docs/linux/man/3-lgamma/">lgamma</a></b>(3), and the man page promises</p>
<p> <br/> &quot;At some time in the future the name gamma will be rehabilitated and used for the Gamma function&quot; <br/>
</p>
<p>This did indeed happen in 4.4BSD, where <b>gamma</b>() computes the Gamma function (with no effect on <i>signgam</i>). However, this came too late, and we now have <b><a href="/docs/linux/man/3-tgamma/">tgamma</a></b>(3), the &quot;true gamma&quot; function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-lgamma/">lgamma</a></b>(3), <b><a href="/docs/linux/man/3-signgam/">signgam</a></b>(3), <b><a href="/docs/linux/man/3-tgamma/">tgamma</a></b>(3)</p>
