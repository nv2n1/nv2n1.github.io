---

title: "endusershell(3)"
name: "endusershell"
section: "3"
letter: "e"
url: "/docs/linux/man/3-endusershell/"
description: "getusershell, setusershell, endusershell – get permitted user shells"
---

<p>getusershell, setusershell, endusershell – get permitted user shells</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
char *getusershell(void);
void setusershell(void);
void endusershell(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getusershell(), setusershell(), endusershell():</p><pre><code>    Since glibc 2.21:
        _DEFAULT_SOURCE
    In glibc 2.19 and 2.20:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    Up to and including glibc 2.19:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getusershell</b>() function returns the next line from the file <i>/etc/shells</i>, opening the file if necessary. The line should contain the pathname of a valid user shell. If <i>/etc/shells</i> does not exist or is unreadable, <b>getusershell</b>() behaves as if <i>/bin/sh</i> and <i>/bin/csh</i> were listed in the file.</p>
<p>The <b>setusershell</b>() function rewinds <i>/etc/shells</i>.</p>
<p>The <b>endusershell</b>() function closes <i>/etc/shells</i>.</p> <h2>RETURN VALUE</h2>
<p>The <b>getusershell</b>() function returns NULL on end-of-file.</p> <h2>FILES</h2>
<p><i>/etc/shells</i></p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getusershell (), setusershell (), endusershell ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-shells/">shells</a></b>(5)</p>
