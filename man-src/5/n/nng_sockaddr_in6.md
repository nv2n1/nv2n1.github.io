---
title: "nng_sockaddr_in6(5)"
name: "nng_sockaddr_in6"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_sockaddr_in6/"
description: "nng_sockaddr_in6 – IPv6 socket address"
---

<p>nng_sockaddr_in6 – IPv6 socket address</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
enum sockaddr_family {
    NNG_AF_INET6 = 4,
};
typedef struct {
    uint16_t sa_family;
    uint16_t sa_port;
    uint8_t  sa_addr[16];
    uint32_t sa_scope;
} nng_sockaddr_in6;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_sockaddr_in6 is the flavor of nng_sockaddr used to represent TCP (and sometimes UDP) addresses, including the Internet Protocol (IP) address and port number.</p>
<p>This structure is used with IPv6 addresses. A different structure, nng_sockaddr_in, is used for IPv4 addresses.</p>
<p>The following structure members are present:</p>
<p>sa_family</p>
<p>This field will always have the value NNG_AF_INET6.</p>
<p>sa_port</p>
<p>This field holds the TCP or UDP port number, in network byte-order. A zero value here is used when no specific port number is indicated.</p>
<p>sa_addr</p>
<p>This field holds the IP address in network-byte order.</p>
<p>sa_scope</p>
<p>This is the scope, and is typically used with link local addresses to identify a specific interface. The details of this are specific to the operating system. This value is presented identically to the underlying system’s, including any byte order considerations.</p>

<p><br/>
<b>Tip</b></p><p>The sa_port and sa_addr fields are in network-byte order to <br/> facilitate their use with system APIs such as inet_ntop(). Most platforms use some form of BSD-derived network API, which uses network-byte order in the various structures (such as sockaddr_in6).</p>
 
<p><br/>
<b>Important</b></p><p>This field appears similar to BSD sockaddr_in6, but it is <br/> <i>not</i> the same, and they may not be used interchangeably.</p>
 <h2>SEE ALSO</h2>
<p>nng_sockaddr(5), nng_sockaddr_in(5), nng_tcp(7), nng(7)</p>
