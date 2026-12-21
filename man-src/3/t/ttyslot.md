---
title: "ttyslot(3)"
name: "ttyslot"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttyslot/"
description: "ttyslot – find the slot of the current user's terminal in some file"
---

<p>ttyslot – find the slot of the current user's terminal in some file</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;       /* See HISTORY */
int ttyslot(void);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>ttyslot():</p><pre><code>    Since glibc 2.24:
        _DEFAULT_SOURCE
    From glibc 2.20 to glibc 2.23:
        _DEFAULT_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)
    glibc 2.19 and earlier:
        _BSD_SOURCE || (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE &lt; 500)</code></pre><h2>DESCRIPTION</h2>
<p>The legacy function <b>ttyslot</b>() returns the index of the current user's entry in some file.</p>
<p>Now &quot;What file?&quot; you ask. Well, let's first look at some history.</p> <h3>Ancient history</h3>
<p>There used to be a file <i>/etc/ttys</i> in UNIX V6, that was read by the <b><a href="/docs/linux/man/1-init/">init</a></b>(1) program to find out what to do with each terminal line. Each line consisted of three characters. The first character was either '0' or '1', where '0' meant &quot;ignore&quot;. The second character denoted the terminal: '8' stood for &quot;/dev/tty8&quot;. The third character was an argument to <b><a href="/docs/linux/man/8-getty/">getty</a></b>(8) indicating the sequence of line speeds to try ('-' was: start trying 110 baud). Thus a typical line was &quot;18-&quot;. A hang on some line was solved by changing the '1' to a '0', signaling init, changing back again, and signaling init again.</p>
<p>In UNIX V7 the format was changed: here the second character was the argument to <b><a href="/docs/linux/man/8-getty/">getty</a></b>(8) indicating the sequence of line speeds to try ('0' was: cycle through 300-1200-150-110 baud; '4' was for the on-line console DECwriter) while the rest of the line contained the name of the tty. Thus a typical line was &quot;14console&quot;.</p>
<p>Later systems have more elaborate syntax. System V-like systems have <i>/etc/inittab</i> instead.</p> <h3>Ancient history (2)</h3>
<p>On the other hand, there is the file <i>/etc/utmp</i> listing the people currently logged in. It is maintained by <b><a href="/docs/linux/man/1-login/">login</a></b>(1). It has a fixed size, and the appropriate index in the file was determined by <b><a href="/docs/linux/man/1-login/">login</a></b>(1) using the <b>ttyslot</b>() call to find the number of the line in <i>/etc/ttys</i> (counting from 1).</p> <h3>The semantics of ttyslot</h3>
<p>Thus, the function <b>ttyslot</b>() returns the index of the controlling terminal of the calling process in the file <i>/etc/ttys</i>, and that is (usually) the same as the index of the entry for the current user in the file <i>/etc/utmp</i>. BSD still has the <i>/etc/ttys</i> file, but System V-like systems do not, and hence cannot refer to it. Thus, on such systems the documentation says that <b>ttyslot</b>() returns the current user's index in the user accounting data base.</p> <h2>RETURN VALUE</h2>
<p>If successful, this function returns the slot number. On error (e.g., if none of the file descriptors 0, 1, or 2 is associated with a terminal that occurs in this data base) it returns 0 on UNIX V6 and V7 and BSD-like systems, but -1 on System V-like systems.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ttyslot ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr>
</table> <h2>VERSIONS</h2>
<p>The utmp file is found in various places on various systems, such as <i>/etc/utmp</i>, <i>/var/adm/utmp</i>, <i>/var/run/utmp</i>.</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>SUSv1; marked as LEGACY in SUSv2; removed in POSIX.1-2001. SUSv2 requires -1 on error.</p>
<p>The glibc2 implementation of this function reads the file <b>_PATH_TTYS</b>, defined in <i>&lt;ttyent.h&gt;</i> as &quot;/etc/ttys&quot;. It returns 0 on error. Since Linux systems do not usually have &quot;/etc/ttys&quot;, it will always return 0.</p>
<p>On BSD-like systems and Linux, the declaration of <b>ttyslot</b>() is provided by <i>&lt;unistd.h&gt;</i>. On System V-like systems, the declaration is provided by <i>&lt;stdlib.h&gt;</i>. Since glibc 2.24, <i>&lt;stdlib.h&gt;</i> also provides the declaration with the following feature test macro definitions:</p>

<pre>(_XOPEN_SOURCE &gt;= 500 ||
        (_XOPEN_SOURCE &amp;&amp; _XOPEN_SOURCE_EXTENDED))
    &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200112L || _XOPEN_SOURCE &gt;= 600)
</pre><p>Minix also has <i>fttyslot</i>(<i>fd</i>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getttyent/">getttyent</a></b>(3), <b><a href="/docs/linux/man/3-ttyname/">ttyname</a></b>(3), <b><a href="/docs/linux/man/5-utmp/">utmp</a></b>(5)</p>
