---
title: "sctp_recvv(3)"
name: "sctp_recvv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sctp_recvv/"
description: "sctp_recvv – Receive a message from a SCTP socket with an extensible way."
---

<p>sctp_recvv – Receive a message from a SCTP socket with an extensible way.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int sctp_recvv(int sd, const struct iovec * iov, int iovlen,
               struct sockaddr * from, socklen_t * fromlen, void * info,
               socklen_t * infolen, unsigned int * infotype, int * flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>sctp_recvv</b> provides an extensible way for the SCTP stack to pass up different SCTP attributes associated with a received message to an application. There are two types of attributes that can be returned by this call: the attribute of the received message and the attribute of the next message in the receive buffer. The caller enables the SCTP_RECVRCVINFO and SCTP_RECVNXTINFO socket options, respectively, to receive these attributes. Attributes of the received message are returned in struct sctp_rcvinfo, and attributes of the next message are returned in struct sctp_nxtinfo. If both options are enabled, both attributes are returned using the following structure.</p>
<p> <br/> struct sctp_recvv_rn { <br/> struct sctp_rcvinfo recvv_rcvinfo; <br/> struct sctp_nxtinfo recvv_nxtinfo; <br/> };</p>
<p><i>sd</i> is the socket descriptor. <i>iov</i> is the scatter buffer, and only one user message is returned in this buffer. <i>iovlen</i> is the number of elements in iov. <i>from</i> is a pointer to a buffer to be filled with the sender of the received message's address. <i>fromlen</i> is an in/out parameter describing the from length. <i>info</i> is a pointer to the buffer to hold the attributes of the received message, the structure type of info is determined by the info_type parameter. <i>infolen</i> is an in/out parameter describing the size of the info buffer. On return, <i>infotype</i> is set to the type of the info buffer, and the current defined values are as follows:</p>
<dl> 
<dt><b>SCTP_RECVV_NOINFO</b></dt> 
<dd>If neither SCTP_RECVRCVINFO nor SCTP_RECVNXTINFO options are enabled, no attribute will be returned. If only the SCTP_RECVNXTINFO option is enabled but there is no next message in the buffer, no attribute will be returned. In these cases, *info_type will be set to SCTP_RECVV_NOINFO.</dd> 
<dt><b>SCTP_RECVV_RCVINFO</b></dt> 
<dd>The type of info is struct sctp_rcvinfo, and the attribute relates to the received message.</dd> 
<dt><b>SCTP_RECVV_NXTINFO</b></dt> 
<dd>The type of info is struct sctp_nxtinfo, and the attribute relates to the next message in the receive buffer. This is the case when only the SCTP_RECVNXTINFO option is enabled and there is a next message in the buffer.</dd> 
<dt><b>SCTP_RECVV_RN</b></dt> 
<dd>The type of info is struct sctp_recvv_rn. The recvv_rcvinfo field is the attribute of the received message, and the recvv_nxtinfo field is the attribute of the next message in the buffer. This is the case when both SCTP_RECVRCVINFO and SCTP_RECVNXTINFO options are enabled and there is a next message in the receive buffer.</dd>
</dl>
<p><i>flags</i> is pointer to an integer to be filled with any message flags (e.g., MSG_NOTIFICATION).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sctp_recvv</b> returns the number of bytes received or -1 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sctp/">sctp</a></b>(7) <b><a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_connectx/">sctp_connectx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_sendmsg/">sctp_sendmsg</a></b>(3), <b>sctp_sendv</b>(3), <b><a href="/docs/linux/man/3-sctp_send/">sctp_send</a></b>(3), <b><a href="/docs/linux/man/3-sctp_peeloff/">sctp_peeloff</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getpaddrs/">sctp_getpaddrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getladdrs/">sctp_getladdrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a></b>(3)</p>
