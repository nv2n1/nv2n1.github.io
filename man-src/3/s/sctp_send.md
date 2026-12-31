---
title: "sctp_send(3)"
name: "sctp_send"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sctp_send/"
description: "sctp_send – Send a message from a SCTP socket."
---

<p>sctp_send – Send a message from a SCTP socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int sctp_send(int sd, const void * msg, size_t len,
                 const struct sctp_sndrcvinfo *sinfo,
                 uint32_t flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>sctp_send</b> is a wrapper library function that can be used to send a message from a socket without the use of the CMSG header structures. <i>sd</i> is the socket descriptor from which the message pointed to by <i>msg</i> of length <i>len</i> is sent. <i>sinfo</i> is a pointer to a sctp_sndrcvinfo structure. <i>flags</i> parameter is composed of a bitwise OR of the flags that can be be passed as the 3rd argument of a standard sendmsg() call.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sctp_sendmsg</b> returns the number of bytes sent or -1 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sctp/">sctp</a></b>(7) <b><a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a></b>(3), <b>sctp_recvv</b>(3), <b><a href="/docs/linux/man/3-sctp_peeloff/">sctp_peeloff</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getpaddrs/">sctp_getpaddrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getladdrs/">sctp_getladdrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a></b>(3), <b><a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a></b>(3), <b>sctp_sendv</b>(3)</p>
