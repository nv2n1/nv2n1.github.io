---

title: "getsockopt(2)"
name: "getsockopt"
section: "2"
letter: "g"
url: "/docs/linux/man/2-getsockopt/"
description: "getsockopt, setsockopt – get and set options on sockets"
---

<p>getsockopt, setsockopt – get and set options on sockets</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int getsockopt(socklen_t *restrict optlen;
               int sockfd, int level, int optname,
               void optval[_Nullable restrict *optlen],
               socklen_t *restrict optlen);
int setsockopt(socklen_t optlen;
               int sockfd, int level, int optname,
               const void optval[optlen],
               socklen_t optlen);</code></pre><h2>DESCRIPTION</h2>
<p><b>getsockopt</b>() and <b>setsockopt</b>() manipulate options for the socket referred to by the file descriptor <i>sockfd</i>. Options may exist at multiple protocol levels; they are always present at the uppermost socket level.</p>
<p>When manipulating socket options, the level at which the option resides and the name of the option must be specified. To manipulate options at the sockets API level, <i>level</i> is specified as <b>SOL_SOCKET</b>. To manipulate options at any other level the protocol number of the appropriate protocol controlling the option is supplied. For example, to indicate that an option is to be interpreted by the <b>TCP</b> protocol, <i>level</i> should be set to the protocol number of <b>TCP</b>; see <b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a></b>(3).</p>
<p>The arguments <i>optval</i> and <i>optlen</i> are used to access option values for <b>setsockopt</b>(). For <b>getsockopt</b>() they identify a buffer in which the value for the requested option(s) are to be returned. For <b>getsockopt</b>(), <i>optlen</i> is a value-result argument, initially containing the size of the buffer pointed to by <i>optval</i>, and modified on return to indicate the actual size of the value returned. If no option value is to be supplied or returned, <i>optval</i> may be NULL.</p>
<p><i>Optname</i> and any specified options are passed uninterpreted to the appropriate protocol module for interpretation. The include file <i>&lt;sys/socket.h&gt;</i> contains definitions for socket level options, described below. Options at other protocol levels vary in format and name; consult the appropriate entries in section 4 of the manual.</p>
<p>Most socket-level options utilize an <i>int</i> argument for <i>optval</i>. For <b>setsockopt</b>(), the argument should be nonzero to enable a boolean option, or zero if the option is to be disabled.</p>
<p>For a description of the available socket options see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7) and the appropriate protocol man pages.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned for the standard options. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p>
<p>Netfilter allows the programmer to define custom socket options with associated handlers; for such options, the return value on success is the value returned by the handler.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd>The argument <i>sockfd</i> is not a valid file descriptor.</dd> 
<dt><b>EFAULT</b></dt> 
<dd>The address pointed to by <i>optval</i> is not in a valid part of the process address space. For <b>getsockopt</b>(), this error may also be returned if <i>optlen</i> is not in a valid part of the process address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>optlen</i> invalid in <b>setsockopt</b>(). In some cases this error can also occur for an invalid value in <i>optval</i> (e.g., for the <b>IP_ADD_MEMBERSHIP</b> option described in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)).</dd> 
<dt><b>ENOPROTOOPT</b></dt> 
<dd>The option is unknown at the level indicated.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>The file descriptor <i>sockfd</i> does not refer to a socket.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, SVr4, 4.4BSD (first appeared in 4.2BSD).</p> <h2>BUGS</h2>
<p>Several of the socket options should be handled at lower levels of the system.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a></b>(3), <b><a href="/docs/linux/man/5-protocols/">protocols</a></b>(5), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7), <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7), <b><a href="/docs/linux/man/7-tcp/">tcp</a></b>(7), <b><a href="/docs/linux/man/7-udp/">udp</a></b>(7), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p>
