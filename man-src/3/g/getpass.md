---

title: "getpass(3)"
name: "getpass"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getpass/"
description: "getpass – get a password"
---

<p>getpass – get a password</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
[[deprecated]] char *getpass(const char *prompt);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getpass():</p><pre><code>    Since glibc 2.2.2:
        _XOPEN_SOURCE &amp;&amp; ! (_POSIX_C_SOURCE &gt;= 200112L)
            || /* glibc &gt;= 2.19: */ _DEFAULT_SOURCE
            || /* glibc &lt;= 2.19: */ _BSD_SOURCE
    Before glibc 2.2.2:
        none</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete. Do not use it. See NOTES. If you want to read input without terminal echoing enabled, see the description of the <i>ECHO</i> flag in <b><a href="/docs/linux/man/3-termios/">termios</a></b>(3type).</p>
<p>The <b>getpass</b>() function opens <i>/dev/tty</i> (the controlling terminal of the process), outputs the string <i>prompt</i>, turns off echoing, reads one line (the &quot;password&quot;), restores the terminal state and closes <i>/dev/tty</i> again.</p> <h2>RETURN VALUE</h2>
<p>The function <b>getpass</b>() returns a pointer to a static buffer containing (the first <b>PASS_MAX</b> bytes of) the password without the trailing newline, terminated by a null byte ('\0'). This buffer may be overwritten by a following call. On error, the terminal state is restored, <i>errno</i> is set to indicate the error, and NULL is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENXIO</b></dt> 
<dd>The process does not have a controlling terminal.</dd>
</dl> <h2>FILES</h2>
<p><i>/dev/tty</i></p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getpass ()</td> <td>Thread safety</td> <td>MT-Unsafe term</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Version 7 AT&amp;T UNIX. Present in SUSv2, but marked LEGACY. Removed in POSIX.1-2001.</p> <h2>NOTES</h2>
<p>You should use instead <b><a href="/docs/linux/man/3-readpassphrase/">readpassphrase</a></b>(3bsd), provided by <i>libbsd</i>.</p>
<p>In the GNU C library implementation, if <i>/dev/tty</i> cannot be opened, the prompt is written to <i>stderr</i> and the password is read from <i>stdin</i>. There is no limit on the length of the password. Line editing is not disabled.</p>
<p>According to SUSv2, the value of <b>PASS_MAX</b> must be defined in <i>&lt;limits.h&gt;</i> in case it is smaller than 8, and can in any case be obtained using <i>sysconf(_SC_PASS_MAX)</i>. However, POSIX.2 withdraws the constants <b>PASS_MAX</b> and <b>_SC_PASS_MAX</b>, and the function <b>getpass</b>(). The glibc version accepts <b>_SC_PASS_MAX</b> and returns <b>BUFSIZ</b> (e.g., 8192).</p> <h2>BUGS</h2>
<p>The calling process should zero the password as soon as possible to avoid leaving the cleartext password visible in the process's address space.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3)</p>
