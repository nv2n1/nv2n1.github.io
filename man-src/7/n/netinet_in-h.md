---
title: "netinet_in.h(7)"
name: "netinet_in-h"
section: "7"
letter: "n"
url: "/docs/linux/man/7-netinet_in-h/"
description: "netinet/in.h – Internet address family"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>netinet/in.h – Internet address family</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/in.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the following types:</p>
<dl> 
<dt><b>in_port_t</b></dt> 
<dd>Equivalent to the type <b>uint16_t</b> as described in <i>&lt;inttypes.h&gt;</i>.</dd> 
<dt><b>in_addr_t</b></dt> 
<dd>Equivalent to the type <b>uint32_t</b> as described in <i>&lt;inttypes.h&gt;</i>.</dd>
</dl>
<p>The <i>&lt;netinet_in.h&gt;</i> header shall define the <b>sa_family_t</b> type as described in <i>&lt;sys/socket.h&gt;</i>.</p>
<p>The <i>&lt;netinet_in.h&gt;</i> header shall define the <b>uint8_t</b> and <b>uint32_t</b> types as described in <i>&lt;inttypes.h&gt;</i>. Inclusion of the <i>&lt;netinet/in.h&gt;</i> header may also make visible all symbols from <i>&lt;inttypes.h&gt;</i> and <i>&lt;sys/socket.h&gt;</i>.</p>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the <b>in_addr</b> structure, which shall include at least the following member:</p>
 <pre>in_addr_t  s_addr</pre> <p>The <i>&lt;netinet/in.h&gt;</i> header shall define the <b>sockaddr_in</b> structure, which shall include at least the following members:</p>
 <pre>sa_family_t     sin_family   AF_INET.
in_port_t       sin_port     Port number.
struct in_addr  sin_addr     IP address.</pre> <p>The <i>sin_port</i> and <i>sin_addr</i> members shall be in network byte order.</p>
<p>The <b>sockaddr_in</b> structure is used to store addresses for the Internet address family. Pointers to this type shall be cast by applications to <b>struct sockaddr *</b> for use with socket functions.</p>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the <b>in6_addr</b> structure, which shall include at least the following member:</p>
 <pre>uint8_t s6_addr[16]</pre> <p>This array is used to contain a 128-bit IPv6 address, stored in network byte order.</p>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the <b>sockaddr_in6</b> structure, which shall include at least the following members:</p>
 <pre>sa_family_t      sin6_family    AF_INET6.
in_port_t        sin6_port      Port number.
uint32_t         sin6_flowinfo  IPv6 traffic class and flow information.
struct in6_addr  sin6_addr      IPv6 address.
uint32_t         sin6_scope_id  Set of interfaces for a scope.</pre> <p>The <i>sin6_port</i> and <i>sin6_addr</i> members shall be in network byte order.</p>
<p>Prior to calling a function in this standard which reads values from a <b>sockaddr_in6</b> structure (for example, <i>bind</i>() or <i>connect</i>()), the application shall ensure that all members of the structure, including any additional non-standard members, if any, are initialized. If the <b>sockaddr_in6</b> structure has a non-standard member, and that member has a value other than the value that would result from default initialization, the behavior of any function in this standard that reads values from the <b>sockaddr_in6</b> structure is implementation-defined. All functions in this standard that return data in a <b>sockaddr_in6</b> structure (for example, <i>getaddrinfo</i>() or <i>accept</i>()) shall initialize the structure in a way that meets the above requirements, and shall ensure that each non-standard member, if any, has a value that produces the same behavior as default initialization would in all functions in this standard which read values from a <b>sockaddr_in6</b> structure.</p>
<p>The <i>sin6_scope_id</i> field is a 32-bit integer that identifies a set of interfaces as appropriate for the scope of the address carried in the <i>sin6_addr</i> field. For a link scope <i>sin6_addr</i>, the application shall ensure that <i>sin6_scope_id</i> is a link index. For a site scope <i>sin6_addr</i>, the application shall ensure that <i>sin6_scope_id</i> is a site index. The mapping of <i>sin6_scope_id</i> to an interface or set of interfaces is implementation-defined.</p>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall declare the following external variable:</p>
 <pre>const struct in6_addr in6addr_any</pre> <p>This variable is initialized by the system to contain the wildcard IPv6 address. The <i>&lt;netinet/in.h&gt;</i> header also defines the IN6ADDR_ANY_INIT macro. This macro must be constant at compile time and can be used to initialize a variable of type <b>struct in6_addr</b> to the IPv6 wildcard address.</p>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall declare the following external variable:</p>
 <pre>const struct in6_addr in6addr_loopback</pre> <p>This variable is initialized by the system to contain the loopback IPv6 address. The <i>&lt;netinet/in.h&gt;</i> header also defines the IN6ADDR_LOOPBACK_INIT macro. This macro must be constant at compile time and can be used to initialize a variable of type <b>struct in6_addr</b> to the IPv6 loopback address.</p>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the <b>ipv6_mreq</b> structure, which shall include at least the following members:</p>
 <pre>struct in6_addr  ipv6mr_multiaddr  IPv6 multicast address.
unsigned         ipv6mr_interface  Interface index.</pre> <p>The <i>&lt;netinet/in.h&gt;</i> header shall define the following symbolic constants for use as values of the <i>level</i> argument of <i>getsockopt</i>() and <i>setsockopt</i>():</p>
<dl> 
<dt>IPPROTO_IP</dt> 
<dd>Internet protocol.</dd> 
<dt>IPPROTO_IPV6</dt> 
<dd>Internet Protocol Version 6.</dd> 
<dt>IPPROTO_ICMP</dt> 
<dd>Control message protocol.</dd> 
<dt>IPPROTO_RAW</dt> 
<dd>Raw IP Packets Protocol.</dd> 
<dt>IPPROTO_TCP</dt> 
<dd>Transmission control protocol.</dd> 
<dt>IPPROTO_UDP</dt> 
<dd>User datagram protocol.</dd>
</dl>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the following symbolic constant for use as a local address in the structure passed to <i>bind</i>():</p>
<dl> 
<dt>INADDR_ANY</dt> 
<dd>IPv4 wildcard address.</dd>
</dl>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the following symbolic constant for use as a destination address in the structures passed to <i>connect</i>(), <i>sendmsg</i>(), and <i>sendto</i>():</p>
<dl> 
<dt>INADDR_BROADCAST</dt> 
<dd>IPv4 broadcast address.</dd>
</dl>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the following symbolic constant, with the value specified, to help applications declare buffers of the proper size to store IPv4 addresses in string form:</p>
<dl> 
<dt>INET_ADDRSTRLEN</dt> 
<dd>16. Length of the string form for IP.</dd>
</dl>
<p>The <i>htonl</i>(), <i>htons</i>(), <i>ntohl</i>(), and <i>ntohs</i>() functions shall be available as described in <i>&lt;arpa/inet.h&gt;</i>. Inclusion of the <i>&lt;netinet/in.h&gt;</i> header may also make visible all symbols from <i>&lt;arpa/inet.h&gt;</i>.</p>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the following symbolic constant, with the value specified, to help applications declare buffers of the proper size to store IPv6 addresses in string form:</p>
<dl> 
<dt>INET6_ADDRSTRLEN</dt> 
<dd>46. Length of the string form for IPv6.</dd>
</dl>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the following symbolic constants, with distinct integer values, for use in the <i>option_name</i> argument in the <i>getsockopt</i>() or <i>setsockopt</i>() functions at protocol level IPPROTO_IPV6:</p>
<dl> 
<dt>IPV6_JOIN_GROUP</dt> 
<dd>Join a multicast group.</dd> 
<dt>IPV6_LEAVE_GROUP</dt> 
<dd>Quit a multicast group.</dd> 
<dt>IPV6_MULTICAST_HOPS</dt> 
<dd>Multicast hop limit.</dd> 
<dt>IPV6_MULTICAST_IF</dt> 
<dd>Interface to use for outgoing multicast packets.</dd> 
<dt>IPV6_MULTICAST_LOOP</dt> 
<dd>Multicast packets are delivered back to the local application.</dd> 
<dt>IPV6_UNICAST_HOPS</dt> 
<dd>Unicast hop limit.</dd> 
<dt>IPV6_V6ONLY</dt> 
<dd>Restrict AF_INET6 socket to IPv6 communications only.</dd>
</dl>
<p>The <i>&lt;netinet/in.h&gt;</i> header shall define the following macros that test for special IPv6 addresses. Each macro is of type <b>int</b> and takes a single argument of type <b>const struct in6_addr *</b>:</p>
<dl> 
<dt>IN6_IS_ADDR_UNSPECIFIED</dt> 
<dd>Unspecified address.</dd> 
<dt>IN6_IS_ADDR_LOOPBACK</dt> 
<dd>Loopback address.</dd> 
<dt>IN6_IS_ADDR_MULTICAST</dt> 
<dd>Multicast address.</dd> 
<dt>IN6_IS_ADDR_LINKLOCAL</dt> 
<dd>Unicast link-local address.</dd> 
<dt>IN6_IS_ADDR_SITELOCAL</dt> 
<dd>Unicast site-local address.</dd> 
<dt>IN6_IS_ADDR_V4MAPPED</dt> 
<dd>IPv4 mapped address.</dd> 
<dt>IN6_IS_ADDR_V4COMPAT</dt> 
<dd>IPv4-compatible address.</dd> 
<dt>IN6_IS_ADDR_MC_NODELOCAL</dt> 
<dd>Multicast node-local address.</dd> 
<dt>IN6_IS_ADDR_MC_LINKLOCAL</dt> 
<dd>Multicast link-local address.</dd> 
<dt>IN6_IS_ADDR_MC_SITELOCAL</dt> 
<dd>Multicast site-local address.</dd> 
<dt>IN6_IS_ADDR_MC_ORGLOCAL</dt> 
<dd>Multicast organization-local address.</dd> 
<dt>IN6_IS_ADDR_MC_GLOBAL</dt> 
<dd>Multicast global address.</dd>
</dl>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>Although applications are required to initialize all members (including any non-standard ones) of a <b>sockaddr_in6</b> structure, the same is not required for the <b>sockaddr_in</b> structure, since historically many applications only initialized the standard members. Despite this, applications are encouraged to initialize <b>sockaddr_in</b> structures in a manner similar to the required initialization of <b>sockaddr_in6</b> structures.</p>
<p>Although it is common practice to initialize a <b>sockaddr_in6</b> structure using:</p>
 <pre>struct sockaddr_in6 sa;
memset(&amp;sa, 0, sizeof sa);</pre> <p>this method is not portable according to this standard, because the structure can contain pointer or floating-point members that are not required to have an all-bits-zero representation after default initialization. Portable methods make use of default initialization; for example:</p>
 <pre>struct sockaddr_in6 sa = { 0 };</pre> <p>or:</p>
 <pre>static struct sockaddr_in6 sa_init;
struct sockaddr_in6 sa = sa_init;</pre> <p>A future version of this standard may require that a pointer object with an all-bits-zero representation is a null pointer, and that <b>sockaddr_in6</b> does not have any floating-point members if a floating-point object with an all-bits-zero representation does not have the value 0.0.</p> <h2>RATIONALE</h2>
<p>The INADDR_ANY and INADDR_BROADCAST values are byte-order-neutral and thus their byte order is not specified. Many implementations have additional constants as extensions, such as INADDR_LOOPBACK, that are not byte-order-neutral. Traditionally, these constants are in host byte order, requiring the use of <i>htonl</i>() when using them in a <b>sockaddr_in</b> structure.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i>Section 4.10</i>, <i>Host and Network Byte Orders</i>, <i><b>&lt;arpa_inet.h&gt;</b></i>, <i><b>&lt;inttypes.h&gt;</b></i>, <i><b>&lt;sys_socket.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>connect</i>()</i>, <i><i>getsockopt</i>()</i>, <i><i>htonl</i>()</i>, <i><i>sendmsg</i>()</i>, <i><i>sendto</i>()</i>, <i><i>setsockopt</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
