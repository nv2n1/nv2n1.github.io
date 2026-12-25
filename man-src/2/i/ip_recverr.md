---
title: "IP_RECVERR(2)"
name: "ip_recverr"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ip_recverr/"
description: "ip_recverr – extended reliable error message passing"
---

<p>IP_RECVERR – extended reliable error message passing</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;  /* Definition of IP* constants */
#include &lt;sys/socket.h&gt;
int setsockopt(int sockfd, IPPROTO_IP, IP_RECVERR,
               const int *enable, sizeof(int));
int getsockopt(int sockfd, IPPROTO_IP, IP_RECVERR,
               int *enabled, sizeof(int));
struct sock_extended_err {
    uint32_t  ee_errno;   /* error number */
    uint8_t   ee_origin;  /* where the error originated */
    uint8_t   ee_type;    /* type */
    uint8_t   ee_code;    /* code */
    uint8_t   ee_pad;
    uint32_t  ee_info;    /* additional information */
    uint32_t  ee_data;    /* other data */
    /* More data may follow */
};
#define SO_EE_ORIGIN_NONE    0
#define SO_EE_ORIGIN_LOCAL   1
#define SO_EE_ORIGIN_ICMP    2
#define SO_EE_ORIGIN_ICMP6   3
struct sockaddr *SO_EE_OFFENDER(struct sock_extended_err *);</code></pre><h2>DESCRIPTION</h2>
<p>Enable extended reliable error message passing (default: disabled).</p>
<p>When enabled on a datagram socket, all generated errors will be queued in a per-socket error queue. When the user receives an error from a socket operation, the errors can be received by calling <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) with the <b>MSG_ERRQUEUE</b> flag set. The <i>sock_extended_err</i> structure describing the error will be passed in an ancillary message with the type <b>IP_RECVERR</b> and the level <b>IPPROTO_IP</b>. This is useful for reliable error handling on unconnected sockets. The received data portion of the error queue contains the error packet.</p>
<p>The <b>IP_RECVERR</b> control message contains a <i>sock_extended_err</i> structure.</p>
<dl> 
<dt><i>.ee_errno</i></dt> 
<dd>contains the <i>errno</i> number of the queued error.</dd> 
<dt><i>.ee_origin</i></dt> 
<dd>is the origin code of where the error originated.</dd>
</dl>
<p>The other fields are protocol-specific.</p>
<p>The macro <b>SO_EE_OFFENDER</b>() returns a pointer to the address of the network object where the error originated from given a pointer to the ancillary message. If this address is not known, the <i>.sa_family</i> member of the <i>sockaddr</i> contains <b>AF_UNSPEC</b> and the other fields of the <i>sockaddr</i> are undefined.</p>
<p>IP uses the <i>sock_extended_err</i> structure as follows:</p>
<dl> 
<dt>•</dt> 
<dd><i>.ee_origin</i> is set to <b>SO_EE_ORIGIN_ICMP</b> for errors received as an ICMP packet, or <b>SO_EE_ORIGIN_LOCAL</b> for locally generated errors. Unknown values should be ignored.</dd> 
<dt>•</dt> 
<dd><i>.ee_type</i> and <i>.ee_code</i> are set from the type and code fields of the ICMP header.</dd> 
<dt>•</dt> 
<dd><i>.ee_info</i> contains the discovered MTU for <b>EMSGSIZE</b> errors.</dd> 
<dt>•</dt> 
<dd>The message also contains the <i>sockaddr_in</i> of the node caused that the error, which can be accessed with the <b>SO_EE_OFFENDER</b>() macro.</dd>
</dl>
<p>The <i>.sin_family</i> field of the <b>SO_EE_OFFENDER</b>() address is <b>AF_UNSPEC</b> when the source was unknown. When the error originated from the network, all IP options (<b><a href="/docs/linux/man/2-ip_options/">IP_OPTIONS</a></b>(2const), <b><a href="/docs/linux/man/2-ip_ttl/">IP_TTL</a></b>(2const), etc.) enabled on the socket and contained in the error packet are passed as control messages. The payload of the packet causing the error is returned as normal payload.</p>
<p>TCP has no error queue; <b>MSG_ERRQUEUE</b> is not permitted on <b>SOCK_STREAM</b> sockets. <b>IP_RECVERR</b> is valid for TCP, but all errors are returned by socket function return or <b>SO_ERROR</b> only.</p>
<p>For raw sockets, <b>IP_RECVERR</b> enables passing of all received ICMP errors to the application, otherwise errors are reported only on connected sockets</p> <h2>ERRORS</h2>
<p>See <b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const). See <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2). See <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 2.2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ip/">IPPROTO_IP</a></b>(2const), <b><a href="/docs/linux/man/2-setsockopt/">setsockopt</a></b>(2), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
