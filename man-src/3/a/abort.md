---

title: "abort(3)"
name: "abort"
section: "3"
letter: "a"
url: "/docs/linux/man/3-abort/"
description: "abort – cause abnormal process termination"
---

<p>abort – cause abnormal process termination</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdlib.h&gt;
[[noreturn]] void abort(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>abort</b>() function first unblocks the <b>SIGABRT</b> signal, and then raises that signal for the calling process (as though <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3) was called). This results in the abnormal termination of the process unless the <b>SIGABRT</b> signal is caught and the signal handler does not return (see <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3)).</p>
<p>If the <b>SIGABRT</b> signal is ignored, or caught by a handler that returns, the <b>abort</b>() function will still terminate the process. It does this by restoring the default disposition for <b>SIGABRT</b> and then raising the signal for a second time.</p>
<p>As with other cases of abnormal termination the functions registered with <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3) and <b>on_exit</b>(3) are not called.</p> <h2>RETURN VALUE</h2>
<p>The <b>abort</b>() function never returns.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>abort ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>SVr4, POSIX.1-2001, 4.3BSD, C89.</p>
<p>Up until glibc 2.26, if the <b>abort</b>() function caused process termination, all open streams were closed and flushed (as with <b><a href="/docs/linux/man/3-fclose/">fclose</a></b>(3)). However, in some cases this could result in deadlocks and data corruption. Therefore, starting with glibc 2.27, <b>abort</b>() terminates the process without flushing streams. POSIX.1 permits either possible behavior, saying that <b>abort</b>() &quot;may include an attempt to effect fclose() on all open streams&quot;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1), <b><a href="/docs/linux/man/2-sigaction/">sigaction</a></b>(2), <b><a href="/docs/linux/man/3-assert/">assert</a></b>(3), <b><a href="/docs/linux/man/3-exit/">exit</a></b>(3), <b><a href="/docs/linux/man/3-longjmp/">longjmp</a></b>(3), <b><a href="/docs/linux/man/3-raise/">raise</a></b>(3)</p>
