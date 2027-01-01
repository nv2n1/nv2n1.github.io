---
title: "sctp_sendv(3)"
name: "sctp_sendv"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sctp_sendv/"
description: "sctp_sendv – Send messages from a SCTP socket with an extensible way."
---

<p>sctp_sendv – Send messages from a SCTP socket with an extensible way.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;netinet/sctp.h&gt;
int sctp_sendv(int sd, const struct iovec * iov, int iovcnt,
               struct sockaddr *addrs, int addrcnt, void * info,
               socklen_t infolen, unsigned int infotype, int flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>sctp_sendv</b> provides an extensible way for an application to communicate different send attributes to the SCTP stack when sending a message. There are three types of attributes that can be used to describe a message to be sent. They are struct sctp_sndinfo, struct sctp_prinfo, and struct sctp_authinfo. The following structure, sctp_sendv_spa, is defined to be used when more than one of the above attributes are needed to describe a message to be sent.</p>
<p> <br/> struct sctp_sendv_spa { <br/> uint32_t sendv_flags; <br/> struct sctp_sndinfo sendv_sndinfo; <br/> struct sctp_prinfo sendv_prinfo; <br/> struct sctp_authinfo sendv_authinfo; <br/> };</p>
<p>The sendv_flags field holds a bitwise OR of SCTP_SEND_SNDINFO_VALID, SCTP_SEND_PRINFO_VALID, and SCTP_SEND_AUTHINFO_VALID indicating if the sendv_sndinfo/sendv_prinfo/sendv_authinfo fields contain valid information.</p>
<p><i>sd</i> is the socket descriptor. <i>iov</i> is the gather buffer, the data in the buffer is treated as a single user message. <i>iovcnt</i> is the number of elements in iov. <i>addrs</i> is an array of addresses to be used to set up an association or a single address to be used to send the message, and NULL is passed in if the caller neither wants to set up an association nor wants to send the message to a specific address. <i>addrcnt</i> is the number of addresses in the addrs array. <i>info</i> is a pointer to the buffer containing the attribute associated with the message to be sent, and the type is indicated by the info_type parameter. <i>infolen</i> is the length of info, in bytes. <i>infotype</i> identifies the type of the information provided in info ,and the current defined values are as follows:</p>
<dl> 
<dt><b>SCTP_SENDV_NOINFO</b></dt> 
<dd>No information is provided. The parameter info is a NULL pointer, and infolen is 0.</dd> 
<dt><b>SCTP_SENDV_SNDINFO</b></dt> 
<dd>The parameter info is pointing to a struct sctp_sndinfo.</dd> 
<dt><b>SCTP_SENDV_PRINFO</b></dt> 
<dd>The parameter info is pointing to a struct sctp_prinfo.</dd> 
<dt><b>SCTP_SENDV_AUTHINFO</b></dt> 
<dd>The parameter info is pointing to a struct sctp_authinfo.</dd> 
<dt><b>SCTP_SENDV_SPA</b></dt> 
<dd>The parameter info is pointing to a struct sctp_sendv_spa.</dd>
</dl>
<p><i>flags</i> The same flags as used by the sendmsg() call flags (e.g., MSG_DONTROUTE).</p> <h2>RETURN VALUE</h2>
<p>On success, <b>sctp_sendv</b> returns the number of bytes sent or -1 if an error occurred.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sctp/">sctp</a></b>(7) <b><a href="/docs/linux/man/3-sctp_bindx/">sctp_bindx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_connectx/">sctp_connectx</a></b>(3), <b><a href="/docs/linux/man/3-sctp_send/">sctp_send</a></b>(3), <b><a href="/docs/linux/man/3-sctp_recvmsg/">sctp_recvmsg</a></b>(3), <b>sctp_recvv</b>(3), <b><a href="/docs/linux/man/3-sctp_peeloff/">sctp_peeloff</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getpaddrs/">sctp_getpaddrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_getladdrs/">sctp_getladdrs</a></b>(3), <b><a href="/docs/linux/man/3-sctp_opt_info/">sctp_opt_info</a></b>(3),</p>
