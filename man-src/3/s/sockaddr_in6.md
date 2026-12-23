---
title: "sockaddr_in6(3)"
name: "sockaddr_in6"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sockaddr_in6/"
description: "sockaddr_in6, in6_addr – IPv6 socket address"
---

<p>sockaddr_in6, in6_addr – IPv6 socket address</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;
struct sockaddr_in6 {
    sa_family_t     sin6_family;    /* AF_INET6 */
    in_port_t       sin6_port;      /* Port number */
    uint32_t        sin6_flowinfo;  /* IPv6 flow info */
    struct in6_addr sin6_addr;      /* IPv6 address */
    uint32_t        sin6_scope_id;  /* Set of interfaces for a scope */
};
struct in6_addr {
    uint8_t   s6_addr[16];
};</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>sockaddr_in6</i></dt> 
<dd>Describes an IPv6 Internet domain socket address.</dd> 
<dt><i>in6_addr</i></dt> 
<dd>Contains a 128-bit IPv6 address, stored in network byte order.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b>sockaddr_in</b>(3type), <b>sockaddr</b>(3type)</p>
