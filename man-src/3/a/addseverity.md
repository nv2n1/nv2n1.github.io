---

title: "addseverity(3)"
name: "addseverity"
section: "3"
letter: "a"
url: "/docs/linux/man/3-addseverity/"
description: "addseverity – introduce new severity classes"
---

<p>addseverity – introduce new severity classes</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fmtmsg.h&gt;
int addseverity(int severity, const char *s);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>addseverity():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _SVID_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>This function allows the introduction of new severity classes which can be addressed by the <i>severity</i> argument of the <b><a href="/docs/linux/man/3-fmtmsg/">fmtmsg</a></b>(3) function. By default, that function knows only how to print messages for severity 0-4 (with strings (none), HALT, ERROR, WARNING, INFO). This call attaches the given string <i>s</i> to the given value <i>severity</i>. If <i>s</i> is NULL, the severity class with the numeric value <i>severity</i> is removed. It is not possible to overwrite or remove one of the default severity classes. The severity value must be nonnegative.</p> <h2>RETURN VALUE</h2>
<p>Upon success, the value <b>MM_OK</b> is returned. Upon error, the return value is <b>MM_NOTOK</b>. Possible errors include: out of memory, attempt to remove a nonexistent or default severity class.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>addseverity ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.1. System V.</p> <h2>NOTES</h2>
<p>New severity classes can also be added by setting the environment variable <b>SEV_LEVEL</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-fmtmsg/">fmtmsg</a></b>(3)</p>
