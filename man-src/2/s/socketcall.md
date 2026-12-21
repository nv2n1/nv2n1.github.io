---

title: "socketcall(2)"
name: "socketcall"
section: "2"
letter: "s"
url: "/docs/linux/man/2-socketcall/"
description: "socketcall – socket system calls"
---

<p>socketcall – socket system calls</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/net.h&gt;        /* Definition of SYS_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_socketcall */
#include &lt;unistd.h&gt;
int syscall(SYS_socketcall, int call, unsigned long *args);</code></pre><p>Note: glibc provides no wrapper for socketcall(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>socketcall</b>() is a common kernel entry point for the socket system calls. <i>call</i> determines which socket function to invoke. <i>args</i> points to a block containing the actual arguments, which are passed through to the appropriate call.</p>
<p>User programs should call the appropriate functions by their usual names. Only standard library implementors and kernel hackers need to know about <b>socketcall</b>().</p>

<table> <tr> <td><i>call</i></td> <td>Man page</td> </tr> <tr> <td>SYS_SOCKET</td> <td>socket (2)</td> </tr> <tr> <td>SYS_BIND</td> <td>bind (2)</td> </tr> <tr> <td>SYS_CONNECT</td> <td>connect (2)</td> </tr> <tr> <td>SYS_LISTEN</td> <td>listen (2)</td> </tr> <tr> <td>SYS_ACCEPT</td> <td>accept (2)</td> </tr> <tr> <td>SYS_GETSOCKNAME</td> <td>getsockname (2)</td> </tr> <tr> <td>SYS_GETPEERNAME</td> <td>getpeername (2)</td> </tr> <tr> <td>SYS_SOCKETPAIR</td> <td>socketpair (2)</td> </tr> <tr> <td>SYS_SEND</td> <td>send (2)</td> </tr> <tr> <td>SYS_RECV</td> <td>recv (2)</td> </tr> <tr> <td>SYS_SENDTO</td> <td>sendto (2)</td> </tr> <tr> <td>SYS_RECVFROM</td> <td>recvfrom (2)</td> </tr> <tr> <td>SYS_SHUTDOWN</td> <td>shutdown (2)</td> </tr> <tr> <td>SYS_SETSOCKOPT</td> <td>setsockopt (2)</td> </tr> <tr> <td>SYS_GETSOCKOPT</td> <td>getsockopt (2)</td> </tr> <tr> <td>SYS_SENDMSG</td> <td>sendmsg (2)</td> </tr> <tr> <td>SYS_RECVMSG</td> <td>recvmsg (2)</td> </tr> <tr> <td>SYS_ACCEPT4</td> <td>accept4 (2)</td> </tr> <tr> <td>SYS_RECVMMSG</td> <td>recvmmsg (2)</td> </tr> <tr> <td>SYS_SENDMMSG</td> <td>sendmmsg (2)</td> </tr>
</table> <h2>VERSIONS</h2>
<p>On some architectures —for example, x86-64 and ARM— there is no <b>socketcall</b>() system call; instead <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), and so on really are implemented as separate system calls.</p> <h2>STANDARDS</h2>
<p>Linux.</p>
<p>On x86-32, <b>socketcall</b>() was historically the only entry point for the sockets API. However, starting in Linux 4.3, direct system calls are provided on x86-32 for the sockets API. This facilitates the creation of <b><a href="/docs/linux/man/2-seccomp/">seccomp</a></b>(2) filters that filter sockets system calls (for new user-space binaries that are compiled to use the new entry points) and also provides a (very) small performance improvement.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2), <b><a href="/docs/linux/man/2-connect/">connect</a></b>(2), <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2), <b><a href="/docs/linux/man/2-listen/">listen</a></b>(2), <b><a href="/docs/linux/man/2-recv/">recv</a></b>(2), <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2), <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2), <b><a href="/docs/linux/man/2-send/">send</a></b>(2), <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2), <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/2-shutdown/">shutdown</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2)</p>
