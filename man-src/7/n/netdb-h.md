---
title: "netdb.h(7)"
name: "netdb-h"
section: "7"
letter: "n"
url: "/docs/linux/man/7-netdb-h/"
description: "netdb.h – definitions for network database operations"
---

<h2>PROLOG</h2>
<p>This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.</p> <h2>NAME</h2>
<p>netdb.h – definitions for network database operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netdb.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <i>&lt;netdb.h&gt;</i> header may define the <b>in_port_t</b> type and the <b>in_addr_t</b> type as described in <i>&lt;netinet/in.h&gt;</i>.</p>
<p>The <i>&lt;netdb.h&gt;</i> header shall define the <b>hostent</b> structure, which shall include at least the following members:</p>
 <pre>char   *h_name       Official name of the host.
char  **h_aliases    A pointer to an array of pointers to
                     alternative host names, terminated by a
                     null pointer.
int     h_addrtype   Address type.
int     h_length     The length, in bytes, of the address.
char  **h_addr_list  A pointer to an array of pointers to network
                     addresses (in network byte order) for the host,
                     terminated by a null pointer.</pre> <p>The <i>&lt;netdb.h&gt;</i> header shall define the <b>netent</b> structure, which shall include at least the following members:</p>
 <pre>char     *n_name      Official, fully-qualified (including the
                      domain) name of the host.
char    **n_aliases   A pointer to an array of pointers to
                      alternative network names, terminated by a
                      null pointer.
int       n_addrtype  The address type of the network.
uint32_t  n_net       The network number, in host byte order.</pre> <p>The <i>&lt;netdb.h&gt;</i> header shall define the <b>uint32_t</b> type as described in <i>&lt;inttypes.h&gt;</i>.</p>
<p>The <i>&lt;netdb.h&gt;</i> header shall define the <b>protoent</b> structure, which shall include at least the following members:</p>
 <pre>char   *p_name     Official name of the protocol.
char  **p_aliases  A pointer to an array of pointers to
                   alternative protocol names, terminated by
                   a null pointer.
int     p_proto    The protocol number.</pre> <p>The <i>&lt;netdb.h&gt;</i> header shall define the <b>servent</b> structure, which shall include at least the following members:</p>
 <pre>char   *s_name     Official name of the service.
char  **s_aliases  A pointer to an array of pointers to
                   alternative service names, terminated by
                   a null pointer.
int     s_port     A value which, when converted to uint16_t,
                   yields the port number in network byte order
                   at which the service resides.
char   *s_proto    The name of the protocol to use when
                   contacting the service.</pre> <p>The <i>&lt;netdb.h&gt;</i> header shall define the IPPORT_RESERVED symbolic constant with the value of the highest reserved Internet port number.</p> <h3>Address Information Structure</h3>
<p>The <i>&lt;netdb.h&gt;</i> header shall define the <b>addrinfo</b> structure, which shall include at least the following members:</p>
 <pre>int               ai_flags      Input flags.
int               ai_family     Address family of socket.
int               ai_socktype   Socket type.
int               ai_protocol   Protocol of socket.
socklen_t         ai_addrlen    Length of socket address.
struct sockaddr  *ai_addr       Socket address of socket.
char             *ai_canonname  Canonical name of service location.
struct addrinfo  *ai_next       Pointer to next in list.</pre> <p>The <i>&lt;netdb.h&gt;</i> header shall define the following symbolic constants that evaluate to bitwise-distinct integer constants for use in the <i>flags</i> field of the <b>addrinfo</b> structure:</p>
<dl> 
<dt>AI_PASSIVE</dt> 
<dd>Socket address is intended for <i>bind</i>().</dd> 
<dt>AI_CANONNAME</dt> 
<dd>Request for canonical name.</dd> 
<dt>AI_NUMERICHOST</dt> 
<dd>Return numeric host address as name.</dd> 
<dt>AI_NUMERICSERV</dt> 
<dd>Inhibit service name resolution.</dd> 
<dt>AI_V4MAPPED</dt> 
<dd>If no IPv6 addresses are found, query for IPv4 addresses and return them to the caller as IPv4-mapped IPv6 addresses.</dd> 
<dt>AI_ALL</dt> 
<dd>Query for both IPv4 and IPv6 addresses.</dd> 
<dt>AI_ADDRCONFIG</dt> 
<dd>Query for IPv4 addresses only when an IPv4 address is configured; query for IPv6 addresses only when an IPv6 address is configured.</dd>
</dl>
<p>The <i>&lt;netdb.h&gt;</i> header shall define the following symbolic constants that evaluate to bitwise-distinct integer constants for use in the <i>flags</i> argument to <i>getnameinfo</i>():</p>
<dl> 
<dt>NI_NOFQDN</dt> 
<dd>Only the nodename portion of the FQDN is returned for local hosts.</dd> 
<dt>NI_NUMERICHOST</dt> 
<dd>The numeric form of the node's address is returned instead of its name.</dd> 
<dt>NI_NAMEREQD</dt> 
<dd>Return an error if the node's name cannot be located in the database.</dd> 
<dt>NI_NUMERICSERV</dt> 
<dd>The numeric form of the service address is returned instead of its name.</dd> 
<dt>NI_NUMERICSCOPE</dt> 
<dd>For IPv6 addresses, the numeric form of the scope identifier is returned instead of its name.</dd> 
<dt>NI_DGRAM</dt> 
<dd>Indicates that the service is a datagram service (SOCK_DGRAM).</dd>
</dl> <h3>Address Information Errors</h3>
<p>The <i>&lt;netdb.h&gt;</i> header shall define the following symbolic constants for use as error values for <i>getaddrinfo</i>() and <i>getnameinfo</i>(). The values shall be suitable for use in <b>#if</b> preprocessing directives.</p>
<dl> 
<dt>EAI_AGAIN</dt> 
<dd>The name could not be resolved at this time. Future attempts may succeed.</dd> 
<dt>EAI_BADFLAGS</dt> 
<dd>The flags had an invalid value.</dd> 
<dt>EAI_FAIL</dt> 
<dd>A non-recoverable error occurred.</dd> 
<dt>EAI_FAMILY</dt> 
<dd>The address family was not recognized or the address length was invalid for the specified family.</dd> 
<dt>EAI_MEMORY</dt> 
<dd>There was a memory allocation failure.</dd> 
<dt>EAI_NONAME</dt> 
<dd>The name does not resolve for the supplied parameters.</dd>
</dl> <p>NI_NAMEREQD is set and the host's name cannot be located, or both <i>nodename</i> and <i>servname</i> were null.</p> <dl> 
<dt>EAI_SERVICE</dt> 
<dd>The service passed was not recognized for the specified socket type.</dd> 
<dt>EAI_SOCKTYPE</dt> 
<dd>The intended socket type was not recognized.</dd> 
<dt>EAI_SYSTEM</dt> 
<dd>A system error occurred. The error code can be found in <i>errno</i>.</dd> 
<dt>EAI_OVERFLOW</dt> 
<dd>An argument buffer overflowed.</dd>
</dl>
<p>The following shall be declared as functions and may also be defined as macros. Function prototypes shall be provided.</p>
 <pre>void              endhostent(void);
void              endnetent(void);
void              endprotoent(void);
void              endservent(void);
void              freeaddrinfo(struct addrinfo *);
const char       *gai_strerror(int);
int               getaddrinfo(const char *restrict, const char *restrict,
                      const struct addrinfo *restrict,
                      struct addrinfo **restrict);
struct hostent   *gethostent(void);
int               getnameinfo(const struct sockaddr *restrict, socklen_t,
                      char *restrict, socklen_t, char *restrict,
                      socklen_t, int);
struct netent    *getnetbyaddr(uint32_t, int);
struct netent    *getnetbyname(const char *);
struct netent    *getnetent(void);
struct protoent  *getprotobyname(const char *);
struct protoent  *getprotobynumber(int);
struct protoent  *getprotoent(void);
struct servent   *getservbyname(const char *, const char *);
struct servent   *getservbyport(int, const char *);
struct servent   *getservent(void);
void              sethostent(int);
void              setnetent(int);
void              setprotoent(int);
void              setservent(int);</pre> <p>The <i>&lt;netdb.h&gt;</i> header shall define the <b>socklen_t</b> type through <b>typedef</b>, as described in <i>&lt;sys/socket.h&gt;</i>.</p>
<p>Inclusion of the <i>&lt;netdb.h&gt;</i> header may also make visible all symbols from <i>&lt;netinet/in.h&gt;</i>, <i>&lt;sys/socket.h&gt;</i>, and <i>&lt;inttypes.h&gt;</i>.</p>
<p><i>The following sections are informative.</i></p> <h2>APPLICATION USAGE</h2>
<p>None.</p> <h2>RATIONALE</h2>
<p>None.</p> <h2>FUTURE DIRECTIONS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><i><b>&lt;inttypes.h&gt;</b></i>, <i><b>&lt;netinet_in.h&gt;</b></i>, <i><b>&lt;sys_socket.h&gt;</b></i></p>
<p>The System Interfaces volume of POSIX.1‐2017, <i><i>bind</i>()</i>, <i><i>endhostent</i>()</i>, <i><i>endnetent</i>()</i>, <i><i>endprotoent</i>()</i>, <i><i>endservent</i>()</i>, <i><i>freeaddrinfo</i>()</i>, <i><i>gai_strerror</i>()</i>, <i><i>getnameinfo</i>()</i></p> <h2>COPYRIGHT</h2>
<p>Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1-2017, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 7, 2018 Edition, Copyright (C) 2018 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at http://www.opengroup.org/unix/online.html .</p>
<p>Any typographical or formatting errors that appear in this page are most likely to have been introduced during the conversion of the source files to man page format. To report such errors, see https://www.kernel.org/doc/man-pages/reporting_bugs.html .</p>
