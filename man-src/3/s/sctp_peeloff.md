---
title: "sctp_peeloff(3)"
name: "sctp_peeloff"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sctp_peeloff/"
description: "sctp_peeloff – Branch off an association into a separate socket."
---

<p>sctp_peeloff – Branch off an association into a separate socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int sctp_peeloff(int sd, sctp_assoc_t assoc_id);
int sctp_peeloff_flags(int sd, sctp_assoc_t assoc_id, unsigned flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>sctp_peeloff</b> branches off an existing association <i>assoc_id</i> on a one-to-many style socket <i>sd</i> into a separate socket. The new socket is a one-to-one style socket.</p>
<p>This is particularly desirable when, for instance, the application wishes to have a number of sporadic message senders/receivers remain under the original one-to-many style socket, but branch off those assocations carrying high volume data traffic into their own separate socket descriptors.</p>
<p><b>sctp_peeloff_flags</b> is a variant of sctp_peeloff, in which flags describing the behavior of the newly peeled off socket can be specified. Currently the supported flags are:</p>
<dl> 
<dt><b>SOCK_NONBLOCK</b></dt> 
<dd>Specifies that the new socket should not block on io operations.</dd> 
<dt><b>SOCK_CLOEXEC</b></dt> 
<dd>Specifies that the new socket should be closed when the owning process calls exec.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, the new socket descriptor representing the branched-off asociation is returned. On error, -1 is returned, and <i>errno</i> is set appropriately.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EBADF</b></dt> 
<dd><i>sd</i> is not a valid descriptor.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>The assoc id passed is invalid or if the socket is a one-to-one style socket.</dd> 
<dt><b>ENOTSOCK</b></dt> 
<dd>Argument is a descriptor for a file, not a socket.</dd>
</dl> <h2>NOTES</h2>
<dl> 
<dt>sctp_peeloff_flags is a linux specific variant of sctp_peeloff. While it will compile on other systems, its use will result in an error return. Portable code should use sctp_peeloff.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sctp/">sctp</a></b>(7) <b><a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_connectx/">sctp_connectx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a></b>(3), <b>sctp_sendv</b>(3), <b><a href="/docs/linux/man/3-sctp_send/">sctp_send</a></b>(3), <b><a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a></b>(3), <b>sctp_recvv</b>(3), <b><a href="/docs/linux/man/3-sctp_getpaddrs/">sctp_getpaddrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getladdrs/">sctp_getladdrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a></b>(3),</p>
