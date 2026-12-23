---
title: "sockaddr_in(3)"
name: "sockaddr_in"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sockaddr_in/"
description: "sockaddr_in, in_addr, in_addr_t, in_port_t – IPv4 socket address"
---

<p>sockaddr_in, in_addr, in_addr_t, in_port_t – IPv4 socket address</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;
struct sockaddr_in {
    sa_family_t     sin_family;     /* AF_INET */
    in_port_t       sin_port;       /* Port number */
    struct in_addr  sin_addr;       /* IPv4 address */
};
struct in_addr {
    in_addr_t s_addr;
};
typedef uint32_t in_addr_t;
typedef uint16_t in_port_t;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><i>sockaddr_in</i></dt> 
<dd>Describes an IPv4 Internet domain socket address.</dd>
<dd><i>.sin_port</i> and <i>.sin_addr</i> are stored in network byte order.</dd></dl> <h2>STANDARDS</h2>
<p>POSIX.1-2024.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b>sockaddr</b>(3type), <b>sockaddr_in6</b>(3type)</p>
