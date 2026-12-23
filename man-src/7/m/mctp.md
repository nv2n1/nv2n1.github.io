---
title: "mctp(7)"
name: "mctp"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mctp/"
description: "mctp – Management Component Transport Protocol"
---

<p>mctp – Management Component Transport Protocol</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/mctp.h&gt;  /* MCTP address type and protocol constants */
#include &lt;sys/socket.h&gt;
mctp_socket = socket(AF_MCTP, SOCK_DGRAM, 0);</code></pre><h2>DESCRIPTION</h2>
<p>Linux implements the Management Component Transport Protocol (MCTP), specified by DMTF spec DSP0236, currently at version 1. This is a connectionless protocol, typically used between devices within a server system. Message reliability and ordering are not guaranteed, but message boundaries are preserved.</p>
<p>The API for MCTP messaging uses a standard sockets interface, using the <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) and <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2) classes of system calls to transfer messages. Messages may be fragmented into packets before transmission, and reassembled at the remote endpoint. This fragmentation and reassembly is transparent to user space.</p> <h3>Address format</h3>
<p>MCTP addresses (also referred to as EIDs, or Endpoint Identifiers) are single-byte values, typed as <i>mctp_eid_t</i>. Packets between a local and remote endpoint are identified by the source and destination EIDs, plus a three-bit tag value.</p>
<p>Addressing data is passed in socket system calls through a <i>sockaddr_mctp</i> structure, defined as:</p>

<pre>typedef uint8_t        mctp_eid_t;
struct mctp_addr {
    mctp_eid_t         s_addr;
};
struct sockaddr_mctp {
    unsigned short     smctp_family;  /* = AF_MCTP */
    uint16_t           __smctp_pad0;
    int                smctp_network; /* local network identifier */
    struct mctp_addr   smctp_addr;    /* EID */
    uint8_t            smctp_type;    /* message type byte */
    uint8_t            smctp_tag;     /* tag value &amp; owner */
    uint8_t            __smctp_pad1;
};
</pre><h3>Sending messages</h3>
<p>Messages can be transmitted using the <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) and <b><a href="/docs/linux/man/2-sendmsg/">sendmsg</a></b>(2) system calls, by providing a <i>sockaddr_mctp</i> structure describing the addressing parameters.</p>

<pre>ssize_t               n;
const char            *buf;
struct sockaddr_mctp  addr;
/* unused fields must be zero */
memset(&amp;addr, 0, sizeof(addr));
/* set message destination */
addr.smctp_family = AF_MCTP;
addr.smctp_network = 0;
addr.smctp_addr.s_addr = 8;  /* remote EID */
addr.smctp_tag = MCTP_TAG_OWNER;
addr.smctp_type = MYPROGRAM_MCTP_TYPE_ECHO;  /* example type */
buf = &quot;hello, world!&quot;
n = sendto(sd, buf, 13, 0,
           (struct sockaddr *) &amp;addr, sizeof(addr));
</pre><p>Here, the sender owns the message tag; so <b>MCTP_TAG_OWNER</b> is used as the tag data. The kernel will allocate a specific tag value for this message. If no tag is available, <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) will return an error, with errno set to <b>EBUSY</b>. This allocated tag remains associated with the socket, so that any replies to the sent message will be received by the same socket.</p>
<p>Sending a MCTP message requires the <b>CAP_NET_RAW</b> capability.</p> <h3>Receiving messages</h3>
<p>Messages can be received using the <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2) and <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) system calls.</p>

<pre>char                  buf[13];
socklen_t             addrlen;
struct sockaddr_mctp  addr;
addrlen = sizeof(addr);
n = recvfrom(sd, buf, sizeof(buf), 0,
             (struct sockaddr *) &amp;addr, &amp;addrlen);
</pre><p>In order to receive an incoming message, the receiver will need to either have previously sent a message to the same endpoint, or performed a <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) to receive all messages of a certain type:</p>

<pre>struct sockaddr_mctp  addr;
addr.smctp_family = AF_MCTP;
addr.smctp_network = MCTP_NET_ANY;
addr.smctp_addr.s_addr = MCTP_ADDR_ANY;
addr.smctp_type = MYPROGRAM_MCTP_TYPE_ECHO;  /* our 'echo' type */
int rc = bind(sd, (struct sockaddr *) &amp;addr, sizeof(addr));
</pre><p>This call requires the <b>CAP_NET_BIND_SERVICE</b> capability, and will result in the socket receiving all messages sent to locally-assigned EIDs, for the specified message type.</p>
<p>After a <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2) or <b><a href="/docs/linux/man/2-recvmsg/">recvmsg</a></b>(2) returns a success condition, the provided address argument will be populated with the sender's network and EID, as well as the tag value used for the message. Any reply to this message should pass the same address and tag value (with the TO bit cleared) to indicate that is is directed to the same remote endpoint.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-socket/">socket</a></b>(7)</p>
<p><i>linux.git/Documentation/networking/mctp.rst</i></p>
<p><a href="https://www.dmtf.org/standards/pmci">The DSP0236 specification</a>.</p>
