---
title: "sctp_sendmsg(3)"
name: "sctp_sendmsg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sctp_sendmsg/"
description: "sctp_sendmsg – Send a message from a SCTP socket."
---

<p>sctp_sendmsg – Send a message from a SCTP socket.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int sctp_sendmsg(int sd, const void * msg, size_t len,
                 struct sockaddr *to, socklen_t tolen,
                 uint32_t ppid, uint32_t flags,
                 uint16_t stream_no, uint32_t timetolive,
                 uint32_t context);</code></pre><h2>DESCRIPTION</h2>
<p><b>sctp_sendmsg</b> is a wrapper library function that can be used to send a message from a socket while using the advanced features of SCTP. <i>sd</i> is the socket descriptor from which the message pointed to by <i>msg</i> of length <i>len</i> is sent. <i>to</i> is the destination address of the message and <i>tolen</i> is the length of the destination address. <i>stream_no</i> identifies the stream number that the application wishes to send this message to. <i>flags</i> parameter is composed of a bitwise OR of the following values.</p>
<dl> 
<dt><b>SCTP_UNORDERED</b></dt> 
<dd>This flags requests the un-ordered delivery of the message.</dd> 
<dt><b>SCTP_ADDR_OVER</b></dt> 
<dd>This flag, in the one-to-many style, requests the SCTP stack to override the primary destination address with address specified in <i>to.</i></dd> 
<dt><b>SCTP_ABORT</b></dt> 
<dd>Setting this flag causes the specified association to abort by sending an ABORT message to the peer(one-to-many style only). The ABORT chunk will contain an error cause 'User Initiated Abort' with cause code 12. The cause specific information of this error cause is provided in <i>msg.</i></dd> 
<dt><b>SCTP_EOF</b></dt> 
<dd>Setting this flag invokes the SCTP graceful shutdown procedure on the specific association(one-to-many style only).</dd> 
<dt><b>SCTP_SENDALL</b></dt> 
<dd>This flag, if set, will cause a one-to-many style socket to send the message to all associations that are currently established on this socket. For the one-to-one style socket, this flag has no effect.</dd> 
<dt><b>SCTP_SACK_IMMEDIATELY</b></dt> 
<dd>This flag allows the application to set the I bit of the last DATA chunk when sending each user message to make sure the corresponding SACK can be sent by peer without delay.</dd> 
<dt><b>SCTP_PR_SCTP_{TTL|RTX|PRIO}</b></dt> 
<dd>One of these 3 pr_policies can be used through this flag with its pr_value set in timetolive parameter for this message. Note that <b>sctp_sendv(3)</b> with infotype SCTP_SENDV_PRINFO also works for PR-SCTP.</dd>
</dl>
<p><i>timetolive</i> specifies the time duration in milliseconds. The sending side will expire the message if the message has not been sent to the peer within this time period. A value of 0 indicates that no timeout should occur on this message. It also works as the pr_value if flags parameter is set to pr_policy. <i>ppid</i> is an opaque unsigned value that is passed to the remote end along with the message. <i>context</i> is a 32 bit opaque value that is passed back to the upper layer along with the undelivered message if an error occurs on the send of the message.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sctp_sendmsg</b> returns the number of bytes sent or -1 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sctp/">sctp</a></b>(7) <b><a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_connectx/">sctp_connectx</a></b>(3), <b>sctp_sendv</b>(3), <b><a href="/docs/linux/man/3-sctp_send/">sctp_send</a></b>(3), <b><a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a></b>(3), <b>sctp_recvv</b>(3), <b><a href="/docs/linux/man/3-sctp_peeloff/">sctp_peeloff</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getpaddrs/">sctp_getpaddrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getladdrs/">sctp_getladdrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a></b>(3),</p>
