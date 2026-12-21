---
title: "SO_PEERSEC(2)"
name: "so_peersec"
section: "2"
letter: "s"
url: "/docs/linux/man/2-so_peersec/"
description: "SO_PEERSEC – get the security context of a peer socker"
---

<p>SO_PEERSEC – get the security context of a peer socker</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
int getsockopt(int sockfd, SOL_SOCKET, SO_PEERSEC,
               void buf[size], size_t size);</code></pre><h2>DESCRIPTION</h2>
<p>If labeled IPSEC or NetLabel is configured on both the sending and receiving hosts, this read-only socket option returns the security context of the peer socket connected to this socket. By default, this will be the same as the security context of the process that created the peer socket unless overridden by the policy or by a process with the required permissions.</p>
<p>The argument to <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) is a pointer to a buffer of the specified length in bytes into which the security context string will be copied. If the buffer length is less than the length of the security context string, then <b><a href="/docs/linux/man/2-getsockopt/">getsockopt</a></b>(2) returns -1, sets <i>errno</i> to <b>ERANGE</b>, and returns the required length via <i>size</i>. The caller should allocate at least <b>NAME_MAX</b> bytes for the buffer initially, although this is not guaranteed to be sufficient. Resizing the buffer to the returned length and retrying may be necessary.</p>
<p>The security context string may include a terminating null character in the returned length, but is not guaranteed to do so: a security context &quot;foo&quot; might be represented as either {'f','o','o'} of length 3 or {'f','o','o','\0'} of length 4, which are considered to be interchangeable. The string is printable, does not contain non-terminating null characters, and is in an unspecified encoding (in particular, it is not guaranteed to be ASCII or UTF-8).</p> <h3>AF_UNIX</h3>
<p>The use of this option for sockets in the <b>AF_UNIX</b> address family is supported since Linux 2.6.2 for connected stream sockets, and since Linux 4.18 also for stream and datagram socket pairs created using <b><a href="/docs/linux/man/2-socketpair/">socketpair</a></b>(2).</p> <h3>AF_INET</h3>
<p>For <b>AF_INET</b> sockets, labeled IPSEC or NetLabel needs to be configured on both the sending and receiving hosts.</p>
<p>The use of this option for sockets in the <b>AF_INET</b> address family is supported since Linux 2.6.17 for TCP sockets, and since Linux 4.17 for SCTP sockets.</p>
<p>For SELinux, NetLabel conveys only the MLS portion of the security context of the peer across the wire, defaulting the rest of the security context to the values defined in the policy for the netmsg initial security identifier (SID). However, NetLabel can be configured to pass full security contexts over loopback. Labeled IPSEC always passes full security contexts as part of establishing the security association (SA) and looks them up based on the association for each packet.</p> <h2>ERRORS</h2>
<p>See <b>SOL_SOCKET</b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
<dl> 
<dt><b>ERANGE</b></dt> 
<dd>The buffer <i>size</i> is not enough.</dd>
</dl> <h2>HISTORY</h2>
<p>Linux 2.6.2.</p> <h2>SEE ALSO</h2>
<p><b>SOL_SOCKET</b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>
