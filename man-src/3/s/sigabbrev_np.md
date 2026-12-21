---
title: "sigabbrev_np(3)"
name: "sigabbrev_np"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sigabbrev_np/"
description: "strsignal, sigabbrev_np, sigdescr_np, sys_siglist – string signal description"
---

<p>strsignal, sigabbrev_np, sigdescr_np, sys_siglist – string signal description</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;
char *strsignal(int sig);
const char *sigdescr_np(int sig);
const char *sigabbrev_np(int sig);
[[deprecated]] extern const char *const sys_siglist[];</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>sigabbrev_np(), sigdescr_np():</p><pre><code>    _GNU_SOURCE</code></pre><p>strsignal():</p><pre><code>    From glibc 2.10 to glibc 2.31:
        _POSIX_C_SOURCE &gt;= 200809L
    Before glibc 2.10:
        _GNU_SOURCE</code></pre><p>sys_siglist:</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    glibc 2.19 and earlier:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>strsignal</b>() function returns a string describing the signal number passed in the argument <i>sig</i>. The string can be used only until the next call to <b>strsignal</b>(). The string returned by <b>strsignal</b>() is localized according to the <b>LC_MESSAGES</b> category in the current locale.</p>
<p>The <b>sigdescr_np</b>() function returns a string describing the signal number passed in the argument <i>sig</i>. Unlike <b>strsignal</b>() this string is not influenced by the current locale.</p>
<p>The <b>sigabbrev_np</b>() function returns the abbreviated name of the signal, <i>sig</i>. For example, given the value <b>SIGINT</b>, it returns the string &quot;INT&quot;.</p>
<p>The (deprecated) array <i>sys_siglist</i> holds the signal description strings indexed by signal number. The <b>strsignal</b>() or the <b>sigdescr_np</b>() function should be used instead of this array; see also VERSIONS.</p> <h2>RETURN VALUE</h2>
<p>The <b>strsignal</b>() function returns the appropriate description string, or an unknown signal message if the signal number is invalid. On some systems (but not on Linux), NULL may instead be returned for an invalid signal number.</p>
<p>The <b>sigdescr_np</b>() and <b>sigabbrev_np</b>() functions return the appropriate description string. The returned string is statically allocated and valid for the lifetime of the program. These functions return NULL for an invalid signal number.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strsignal ()</td> <td>Thread safety</td> <td>MT-Unsafe race:strsignal locale</td> </tr> <tr> <td>sigdescr_np (), sigabbrev_np ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>strsignal</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>sigdescr_np</b>()</dt> 
 
<dt><b>sigabbrev_np</b>()</dt> 
<dd>GNU.</dd> 
<dt><i>sys_siglist</i></dt> 
<dd>None.</dd>
</dl> <h2>HISTORY</h2>
<dl> 
<dt><b>strsignal</b>()</dt> 
<dd>POSIX.1-2008. Solaris, BSD.</dd> 
<dt><b>sigdescr_np</b>()</dt> 
 
<dt><b>sigabbrev_np</b>()</dt> 
<dd>glibc 2.32.</dd> 
<dt><i>sys_siglist</i></dt> 
<dd>Removed in glibc 2.32.</dd>
</dl> <h2>NOTES</h2>
<p><b>sigdescr_np</b>() and <b>sigabbrev_np</b>() are thread-safe and async-signal-safe.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-psignal/">psignal</a></b>(3), <b><a href="/docs/linux/man/3-strerror/">strerror</a></b>(3)</p>
