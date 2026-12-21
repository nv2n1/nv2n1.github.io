---
title: "rpmatch(3)"
name: "rpmatch"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rpmatch/"
description: "rpmatch – determine if the answer to a question is affirmative or negative"
---

<p>rpmatch – determine if the answer to a question is affirmative or negative</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
int rpmatch(const char *response);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>rpmatch():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>rpmatch</b>() handles a user response to yes or no questions, with support for internationalization.</p>
<p><i>response</i> should be a null-terminated string containing a user-supplied response, perhaps obtained with <b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3) or <b><a href="/docs/linux/man/3-getline/">getline</a></b>(3).</p>
<p>The user's language preference is taken into account per the environment variables <b>LANG</b>, <b>LC_MESSAGES</b>, and <b>LC_ALL</b>, if the program has called <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3) to effect their changes.</p>
<p>Regardless of the locale, responses matching <b>^[Yy]</b> are always accepted as affirmative, and those matching <b>^[Nn]</b> are always accepted as negative.</p> <h2>RETURN VALUE</h2>
<p>After examining <i>response</i>, <b>rpmatch</b>() returns 0 for a recognized negative response (&quot;no&quot;), 1 for a recognized positive response (&quot;yes&quot;), and -1 when the value of <i>response</i> is unrecognized.</p> <h2>ERRORS</h2>
<p>A return value of -1 may indicate either an invalid input, or some other error. It is incorrect to only test if the return value is nonzero.</p>
<p><b>rpmatch</b>() can fail for any of the reasons that <b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3) or <b><a href="/docs/linux/man/3-regexec/">regexec</a></b>(3) can fail; the error is not available from <i>errno</i> or anywhere else, but indicates a failure of the regex engine (but this case is indistinguishable from that of an unrecognized value of <i>response</i>).</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>rpmatch ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>GNU, FreeBSD, AIX.</p> <h2>BUGS</h2>
<p>The <b>YESEXPR</b> and <b>NOEXPR</b> of some locales (including &quot;C&quot;) only inspect the first character of the <i>response</i>. This can mean that &quot;yno&quot; et al. resolve to <b>1</b>. This is an unfortunate historical side-effect which should be fixed in time with proper localisation, and should not deter from <b>rpmatch</b>() being the proper way to distinguish between binary answers.</p> <h2>EXAMPLES</h2>
<p>The following program displays the results when <b>rpmatch</b>() is applied to the string given in the program's command-line argument.</p>

<pre>#define _DEFAULT_SOURCE
#include &lt;locale.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#define streq(...)  (strcmp(__VA_ARGS__) == 0)
int
main(int argc, char *argv[])
{
    if (argc != 2 || streq(argv[1], &quot;--help&quot;)) {
        fprintf(stderr, &quot;%s response\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    setlocale(LC_ALL, &quot;&quot;);
    printf(&quot;rpmatch() returns: %d\n&quot;, rpmatch(argv[1]));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fgets/">fgets</a></b>(3), <b><a href="/docs/linux/man/3-getline/">getline</a></b>(3), <b><a href="/docs/linux/man/3-nl_langinfo/">nl_langinfo</a></b>(3), <b><a href="/docs/linux/man/3-regcomp/">regcomp</a></b>(3), <b><a href="/docs/linux/man/3-setlocale/">setlocale</a></b>(3)</p>
