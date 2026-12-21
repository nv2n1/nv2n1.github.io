---
title: "ipv6(7)"
name: "ipv6"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipv6/"
description: "ipv6 – Linux IPv6 protocol implementation"
---

<p>ipv6 – Linux IPv6 protocol implementation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
tcp6_socket = socket(AF_INET6, SOCK_STREAM, 0);
raw6_socket = socket(AF_INET6, SOCK_RAW, protocol);
udp6_socket = socket(AF_INET6, SOCK_DGRAM, protocol);</code></pre><h2>DESCRIPTION</h2>
<p>Linux 2.2 optionally implements the Internet Protocol, version 6. This man page contains a description of the IPv6 basic API as implemented by the Linux kernel and glibc 2.1. The interface is based on the BSD sockets interface; see <b><a href="/docs/linux/man/7-socket/">socket</a></b>(7).</p>
<p>The IPv6 API aims to be mostly compatible with the IPv4 API (see <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)). Only differences are described in this man page.</p>
<p>To bind an <b>AF_INET6</b> socket to any process, the local address should be copied from the <i>in6addr_any</i> variable which has <i>in6_addr</i> type. In static initializations, <b>IN6ADDR_ANY_INIT</b> may also be used, which expands to a constant expression. Both of them are in network byte order.</p>
<p>The IPv6 loopback address (::1) is available in the global <i>in6addr_loopback</i> variable. For initializations, <b>IN6ADDR_LOOPBACK_INIT</b> should be used.</p>
<p>IPv4 connections can be handled with the v6 API by using the v4-mapped-on-v6 address type; thus a program needs to support only this API type to support both protocols. This is handled transparently by the address handling functions in the C library.</p>
<p>IPv4 and IPv6 share the local port space. When you get an IPv4 connection or packet to an IPv6 socket, its source address will be mapped to v6.</p> <h3>Address format</h3><pre>struct sockaddr_in6 {
    sa_family_t     sin6_family;   /* AF_INET6 */
    in_port_t       sin6_port;     /* port number */
    uint32_t        sin6_flowinfo; /* IPv6 flow information */
    struct in6_addr sin6_addr;     /* IPv6 address */
    uint32_t        sin6_scope_id; /* Scope ID (new in Linux 2.4) */
};
struct in6_addr {
    unsigned char   s6_addr[16];   /* IPv6 address */
};
</pre><p><i>sin6_family</i> is always set to <b>AF_INET6</b>; <i>sin6_port</i> is the protocol port (see <i>sin_port</i> in <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)); <i>sin6_flowinfo</i> is the IPv6 flow identifier; <i>sin6_addr</i> is the 128-bit IPv6 address. <i>sin6_scope_id</i> is an ID depending on the scope of the address. It is new in Linux 2.4. Linux supports it only for link-local addresses, in that case <i>sin6_scope_id</i> contains the interface index (see <b><a href="/docs/linux/man/7-netdevice/">netdevice</a></b>(7))</p>
<p>IPv6 supports several address types: unicast to address a single host, multicast to address a group of hosts, anycast to address the nearest member of a group of hosts (not implemented in Linux), IPv4-on-IPv6 to address an IPv4 host, and other reserved address types.</p>
<p>The address notation for IPv6 is a group of 8 4-digit hexadecimal numbers, separated with a ':'. &quot;::&quot; stands for a string of 0 bits. Special addresses are ::1 for loopback and ::FFFF:&lt;IPv4 address&gt; for IPv4-mapped-on-IPv6.</p>
<p>The port space of IPv6 is shared with IPv4.</p> <h3>Socket options</h3>
<p>See <b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENODEV</b></dt> 
<dd>The user tried to <b><a href="/docs/linux/man/2-bind/">bind</a></b>(2) to a link-local IPv6 address, but the <i>sin6_scope_id</i> in the supplied <i>sockaddr_in6</i> structure is not a valid interface index.</dd>
</dl> <h2>VERSIONS</h2>
<p>Linux 2.4 will break binary compatibility for the <i>sockaddr_in6</i> for 64-bit hosts by changing the alignment of <i>in6_addr</i> and adding an additional <i>sin6_scope_id</i> field. The kernel interfaces stay compatible, but a program including <i>sockaddr_in6</i> or <i>in6_addr</i> into other structures may not be. This is not a problem for 32-bit hosts like i386.</p>
<p>The <i>sin6_flowinfo</i> field is new in Linux 2.4. It is transparently passed/read by the kernel when the passed address length contains it. Some programs that pass a longer address buffer and then check the outgoing address length may break.</p> <h2>NOTES</h2>
<p>The <i>sockaddr_in6</i> structure is bigger than the generic <i>sockaddr</i>. Programs that assume that all address types can be stored safely in a <i>struct sockaddr</i> need to be changed to use <i>struct sockaddr_storage</i> for that instead.</p>
<p><b>SOL_IP</b>, <b>SOL_IPV6</b>, <b>SOL_ICMPV6</b>, and other <b>SOL_*</b> socket options are nonportable variants of <b>IPPROTO_*</b>. See also <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7).</p> <h2>BUGS</h2>
<p>The IPv6 extended API as in RFC 2292 is currently only partly implemented; although the 2.2 kernel has near complete support for receiving options, the macros for generating IPv6 options are missing in glibc 2.1.</p>
<p>IPSec support for EH and AH headers is missing.</p>
<p>Flow label management is not complete and not documented here.</p>
<p>This man page is not complete.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ipproto_ipv6/">IPPROTO_IPV6</a></b>(2const), <b><a href="/docs/linux/man/7-ip/">ip</a></b>(7)</p>
<p>RFC 2553: IPv6 BASIC API; Linux tries to be compliant to this. RFC 2460: IPv6 specification.</p>
