---

title: "socketpair(2)"
name: "socketpair"
section: "2"
letter: "s"
url: "/docs/linux/man/2-socketpair/"
description: "socketpair – create a pair of connected sockets"
---

<p>socketpair – create a pair of connected sockets</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int socketpair(int domain, int type, int protocol, int sv[2]);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>socketpair</b>() call creates an unnamed pair of connected sockets in the specified <i>domain</i>, of the specified <i>type</i>, and using the optionally specified <i>protocol</i>. For further details of these arguments, see <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2).</p>
<p>The file descriptors used in referencing the new sockets are returned in <i>sv[0]</i> and <i>sv[1]</i>. The two sockets are indistinguishable.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, <i>errno</i> is set to indicate the error, and <i>sv</i> is left unchanged</p>
<p>On Linux (and other systems), <b>socketpair</b>() does not modify <i>sv</i> on failure. A requirement standardizing this behavior was added in POSIX.1-2008 TC2.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EAFNOSUPPORT</b></dt> 
<dd>The specified address family is not supported on this machine.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The address <i>sv</i> does not specify a valid part of the process address space.</dd> 
<dt><b>EMFILE</b></dt> 
<dd>The per-process limit on the number of open file descriptors has been reached.</dd> 
<dt><b>ENFILE</b></dt> 
<dd>The system-wide limit on the total number of open files has been reached.</dd> 
<dt><b>EOPNOTSUPP</b></dt> 
<dd>The specified protocol does not support creation of socket pairs.</dd> 
<dt><b>EPROTONOSUPPORT</b></dt> 
<dd>The specified protocol is not supported on this machine.</dd>
</dl> <h2>VERSIONS</h2>
<p>On Linux, the only supported domains for this call are <b>AF_UNIX</b> (or synonymously, <b>AF_LOCAL</b>) and <b>AF_TIPC</b> (since Linux 4.12).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, 4.2BSD.</p>
<p>It is generally portable to/from non-BSD systems supporting clones of the BSD socket layer (including System V variants).</p>
<dl> 
<dt><b>SOCK_CLOEXEC</b></dt> 
 
<dt><b>SOCK_NONBLOCK</b></dt> 
<dd>POSIX.1-2024; Linux 2.6.27. (See <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2).)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-pipe/">pipe</a></b>(2), <b><a href="/docs/linux/man/2-read/">read</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/2-write/">write</a></b>(2), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
