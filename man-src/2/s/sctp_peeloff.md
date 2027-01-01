---
title: "sctp_peeloff(2)"
name: "sctp_peeloff"
section: "2"
letter: "s"
url: "/docs/linux/man/2-sctp_peeloff/"
description: "sctp_peeloff – detach an association from a one-to-many socket to its own fd"
---

<p><code>sctp_peeloff</code> – detach an association from a one-to-many socket to its own fd</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int
sctp_peeloff(int s, sctp_assoc_t id);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>sctp_peeloff</code>() system call attempts detach the association specified by <var>id</var> into its own separate socket.</p> <h2>RETURN VALUES</h2>
<p>The call returns -1 on failure and the new socket descriptor upon success.</p> <h2>ERRORS</h2>
<p>The <code>sctp_peeloff</code>() system call can return the following errors:</p>
<dl> 
<dt>[<code>ENOTCONN</code>]</dt> 
<dd>The <var>id</var> given to the call does not map to a valid association.</dd> 
<dt>[<code>E2BIG</code>]</dt> 
<dd>The size of the address list exceeds the amount of data provided.</dd> 
<dt>[<code>EBADF</code>]</dt> 
<dd>The argument <var>s</var> is not a valid descriptor.</dd> 
<dt>[<code>ENOTSOCK</code>]</dt> 
<dd>The argument <var>s</var> is not a socket.</dd>
</dl> <h2>SEE ALSO</h2>
<p>sctp(4)</p>
