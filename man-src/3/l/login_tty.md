---

title: "login_tty(3)"
name: "login_tty"
section: "3"
letter: "l"
url: "/docs/linux/man/3-login_tty/"
description: "openpty, login_tty, forkpty – terminal utility functions"
---

<p>openpty, login_tty, forkpty – terminal utility functions</p> <h2>LIBRARY</h2>
<p>System utilities library (<i>libutil</i>, <i>-lutil</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pty.h&gt;
int openpty(int *amaster, int *aslave, char *name,
              const struct termios *termp,
              const struct winsize *winp);
pid_t forkpty(int *amaster, char *name,
              const struct termios *termp,
              const struct winsize *winp);
#include &lt;utmp.h&gt;
int login_tty(int fd);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openpty</b>() function finds an available pseudoterminal and returns file descriptors for the master and slave in <i>amaster</i> and <i>aslave</i>. If <i>name</i> is not NULL, the filename of the slave is returned in <i>name</i>. If <i>termp</i> is not NULL, the terminal parameters of the slave will be set to the values in <i>termp</i>. If <i>winp</i> is not NULL, the window size of the slave will be set to the values in <i>winp</i>.</p>
<p>The <b>login_tty</b>() function prepares for a login on the terminal referred to by the file descriptor <i>fd</i> (which may be a real terminal device, or the slave of a pseudoterminal as returned by <b>openpty</b>()) by creating a new session, making <i>fd</i> the controlling terminal for the calling process, setting <i>fd</i> to be the standard input, output, and error streams of the current process, and closing <i>fd</i>.</p>
<p>The <b>forkpty</b>() function combines <b>openpty</b>(), <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), and <b>login_tty</b>() to create a new process operating in a pseudoterminal. A file descriptor referring to master side of the pseudoterminal is returned in <i>amaster</i>. If <i>name</i> is not NULL, the buffer it points to is used to return the filename of the slave. The <i>termp</i> and <i>winp</i> arguments, if not NULL, will determine the terminal attributes and window size of the slave side of the pseudoterminal.</p> <h2>RETURN VALUE</h2>
<p>If a call to <b>openpty</b>(), <b>login_tty</b>(), or <b>forkpty</b>() is not successful, -1 is returned and <i>errno</i> is set to indicate the error. Otherwise, <b>openpty</b>(), <b>login_tty</b>(), and the child process of <b>forkpty</b>() return 0, and the parent process of <b>forkpty</b>() returns the process ID of the child process.</p> <h2>ERRORS</h2>
<p><b>openpty</b>() fails if:</p>
<dl> 
<dt><b>ENOENT</b></dt> 
<dd>There are no available terminals.</dd>
</dl>
<p><b>login_tty</b>() fails if <b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2) fails to set <i>fd</i> to the controlling terminal of the calling process.</p>
<p><b>forkpty</b>() fails if either <b>openpty</b>() or <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) fails.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>forkpty (), openpty ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>login_tty ()</td> <td>Thread safety</td> <td>MT-Unsafe race:ttyname</td> </tr>
</table> <h2>STANDARDS</h2>
<p>BSD.</p> <h2>HISTORY</h2>
<p>The <b>const</b> modifiers were added to the structure pointer arguments of <b>openpty</b>() and <b>forkpty</b>() in glibc 2.8.</p>
<p>Before glibc 2.0.92, <b>openpty</b>() returns file descriptors for a BSD pseudoterminal pair; since glibc 2.0.92, it first attempts to open a UNIX 98 pseudoterminal pair, and falls back to opening a BSD pseudoterminal pair if that fails.</p> <h2>BUGS</h2>
<p>Nobody knows how much space should be reserved for <i>name</i>. So, calling <b>openpty</b>() or <b>forkpty</b>() with non-NULL <i>name</i> may not be secure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-fork/">fork</a></b>(2), <b><a href="/docs/linux/man/3-ttyname/">ttyname</a></b>(3), <b><a href="/docs/linux/man/7-pty/">pty</a></b>(7)</p>
