---

title: "getnameinfo(3)"
name: "getnameinfo"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getnameinfo/"
description: "getnameinfo – address-to-name translation in protocol-independent manner"
---

<p>getnameinfo – address-to-name translation in protocol-independent manner</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netdb.h&gt;
int getnameinfo(socklen_t hostlen, socklen_t servlen;
                const struct sockaddr *restrict addr, socklen_t addrlen,
                char host[_Nullable restrict hostlen],
                socklen_t hostlen,
                char serv[_Nullable restrict servlen],
                socklen_t servlen,
                int flags);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>getnameinfo():</p><pre><code>    Since glibc 2.22:
        _POSIX_C_SOURCE &gt;= 200112L
    glibc 2.21 and earlier:
        _POSIX_C_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getnameinfo</b>() function is the inverse of <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3): it converts a socket address to a corresponding host and service, in a protocol-independent manner. It combines the functionality of <b><a href="/docs/linux/man/3-gethostbyaddr/">gethostbyaddr</a></b>(3) and <b><a href="/docs/linux/man/3-getservbyport/">getservbyport</a></b>(3), but unlike those functions, <b>getnameinfo</b>() is reentrant and allows programs to eliminate IPv4-versus-IPv6 dependencies.</p>
<p>The <i>addr</i> argument is a pointer to a generic socket address structure (of type <i>sockaddr_in</i> or <i>sockaddr_in6</i>) of size <i>addrlen</i> that holds the input IP address and port number. The arguments <i>host</i> and <i>serv</i> are pointers to caller-allocated buffers (of size <i>hostlen</i> and <i>servlen</i> respectively) into which <b>getnameinfo</b>() places null-terminated strings containing the host and service names respectively.</p>
<p>The caller can specify that no hostname (or no service name) is required by providing a NULL <i>host</i> (or <i>serv</i>) argument or a zero <i>hostlen</i> (or <i>servlen</i>) argument. However, at least one of hostname or service name must be requested.</p>
<p>The <i>flags</i> argument modifies the behavior of <b>getnameinfo</b>() as follows:</p>
<dl> 
<dt><b>NI_NAMEREQD</b></dt> 
<dd>If set, then an error is returned if the hostname cannot be determined.</dd> 
<dt><b>NI_DGRAM</b></dt> 
<dd>If set, then the service is datagram (UDP) based rather than stream (TCP) based. This is required for the few ports (512–514) that have different services for UDP and TCP.</dd> 
<dt><b>NI_NOFQDN</b></dt> 
<dd>If set, return only the hostname part of the fully qualified domain name for local hosts.</dd> 
<dt><b>NI_NUMERICHOST</b></dt> 
<dd>If set, then the numeric form of the hostname is returned. (When not set, this will still happen in case the node's name cannot be determined.)</dd> 
<dt><b>NI_NUMERICSERV</b></dt> 
<dd>If set, then the numeric form of the service address is returned. (When not set, this will still happen in case the service's name cannot be determined.)</dd>
</dl> <h3>Extensions to getnameinfo() for Internationalized Domain Names</h3>
<p>Starting with glibc 2.3.4, <b>getnameinfo</b>() has been extended to selectively allow hostnames to be transparently converted to and from the Internationalized Domain Name (IDN) format (see RFC 3490, <i>Internationalizing Domain Names in Applications (IDNA)</i>). Three new flags are defined:</p>
<dl> 
<dt><b>NI_IDN</b></dt> 
<dd>If this flag is used, then the name found in the lookup process is converted from IDN format to the locale's encoding if necessary. ASCII-only names are not affected by the conversion, which makes this flag usable in existing programs and environments.</dd> 
<dt><b>NI_IDN_ALLOW_UNASSIGNED</b></dt> 
 
<dt><b>NI_IDN_USE_STD3_ASCII_RULES</b></dt> 
<dd>Setting these flags will enable the IDNA_ALLOW_UNASSIGNED (allow unassigned Unicode code points) and IDNA_USE_STD3_ASCII_RULES (check output to make sure it is a STD3 conforming hostname) flags respectively to be used in the IDNA handling.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned, and node and service names, if requested, are filled with null-terminated strings, possibly truncated to fit the specified buffer lengths. On error, one of the following nonzero error codes is returned:</p>
<dl> 
<dt><b>EAI_AGAIN</b></dt> 
<dd>The name could not be resolved at this time. Try again later.</dd> 
<dt><b>EAI_BADFLAGS</b></dt> 
<dd>The <i>flags</i> argument has an invalid value.</dd> 
<dt><b>EAI_FAIL</b></dt> 
<dd>A nonrecoverable error occurred.</dd> 
<dt><b>EAI_FAMILY</b></dt> 
<dd>The address family was not recognized, or the address length was invalid for the specified family.</dd> 
<dt><b>EAI_MEMORY</b></dt> 
<dd>Out of memory.</dd> 
<dt><b>EAI_NONAME</b></dt> 
<dd>The name does not resolve for the supplied arguments. <b>NI_NAMEREQD</b> is set and the host's name cannot be located, or neither hostname nor service name were requested.</dd> 
<dt><b>EAI_OVERFLOW</b></dt> 
<dd>The buffer pointed to by <i>host</i> or <i>serv</i> was too small.</dd> 
<dt><b>EAI_SYSTEM</b></dt> 
<dd>A system error occurred. The error code can be found in <i>errno</i>.</dd>
</dl>
<p>The <b><a href="/docs/linux/man/3-gai_strerror/">gai_strerror</a></b>(3) function translates these error codes to a human readable string, suitable for error reporting.</p> <h2>FILES</h2>
<p><i>/etc/hosts</i> <br/> <i>/etc/nsswitch.conf</i> <br/> <i>/etc/resolv.conf</i></p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getnameinfo ()</td> <td>Thread safety</td> <td>MT-Safe env locale</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008. RFC 2553.</p> <h2>HISTORY</h2>
<p>glibc 2.1. POSIX.1-2001.</p>
<p>Before glibc 2.2, the <i>hostlen</i> and <i>servlen</i> arguments were typed as <i>size_t</i>.</p> <h2>NOTES</h2>
<p>In order to assist the programmer in choosing reasonable sizes for the supplied buffers, <i>&lt;netdb.h&gt;</i> defines the constants</p>

<pre>#define NI_MAXHOST      1025
#define NI_MAXSERV      32
</pre><p>Since glibc 2.8, these definitions are exposed only if suitable feature test macros are defined, namely: <b>_GNU_SOURCE</b>, <b>_DEFAULT_SOURCE</b> (since glibc 2.19), or (in glibc versions up to and including 2.19) <b>_BSD_SOURCE</b> or <b>_SVID_SOURCE</b>.</p>
<p>The former is the constant <b>MAXDNAME</b> in recent versions of BIND's <i>&lt;arpa/nameser.h&gt;</i> header file. The latter is a guess based on the services listed in the current Assigned Numbers RFC.</p> <h2>EXAMPLES</h2>
<p>The following code tries to get the numeric hostname and service name, for a given socket address. Note that there is no hardcoded reference to a particular address family.</p>

<pre>struct sockaddr *addr;     /* input */
socklen_t addrlen;         /* input */
char hbuf[NI_MAXHOST], sbuf[NI_MAXSERV];
if (getnameinfo(addr, addrlen, hbuf, sizeof(hbuf), sbuf,
            sizeof(sbuf), NI_NUMERICHOST | NI_NUMERICSERV) == 0)
    printf(&quot;host=%s, serv=%s\n&quot;, hbuf, sbuf);
</pre><p>The following version checks if the socket address has a reverse address mapping.</p>

<pre>struct sockaddr *addr;     /* input */
socklen_t addrlen;         /* input */
char hbuf[NI_MAXHOST];
if (getnameinfo(addr, addrlen, hbuf, sizeof(hbuf),
            NULL, 0, NI_NAMEREQD))
    printf(&quot;could not resolve hostname&quot;);
else
    printf(&quot;host=%s\n&quot;, hbuf);
</pre><p>An example program using <b>getnameinfo</b>() can be found in <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-accept/">accept</a></b>(2), <b><a href="/docs/linux/man/2-getpeername/">getpeername</a></b>(2), <b><a href="/docs/linux/man/2-getsockname/">getsockname</a></b>(2), <b><a href="/docs/linux/man/2-recvfrom/">recvfrom</a></b>(2), <b><a href="/docs/linux/man/2-socket/">socket</a></b>(2), <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), <b><a href="/docs/linux/man/3-gethostbyaddr/">gethostbyaddr</a></b>(3), <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3), <b><a href="/docs/linux/man/3-getservbyport/">getservbyport</a></b>(3), <b><a href="/docs/linux/man/3-inet_ntop/">inet_ntop</a></b>(3), <b><a href="/docs/linux/man/5-hosts/">hosts</a></b>(5), <b><a href="/docs/linux/man/5-services/">services</a></b>(5), <b><a href="/docs/linux/man/7-hostname/">hostname</a></b>(7), <b><a href="/docs/linux/man/8-named/">named</a></b>(8)</p>
<p>R. Gilligan, S. Thomson, J. Bound and W. Stevens, <i>Basic Socket Interface Extensions for IPv6</i>, RFC 2553, March 1999.</p>
<p>Tatsuya Jinmei and Atsushi Onoe, <i>An Extension of Format for IPv6 Scoped Addresses</i>, internet draft, work in progress <a href="ftp://ftp.ietf.org/internet-drafts/draft-ietf-ipngwg-scopedaddr-format-02.txt">ftp://ftp.ietf.org/internet-drafts/draft-ietf-ipngwg-scopedaddr-format-02.txt</a>.</p>
<p>Craig Metz, <i>Protocol Independence Using the Sockets API</i>, Proceedings of the freenix track: 2000 USENIX annual technical conference, June 2000 <a href="http://www.usenix.org/publications/library/proceedings/usenix2000/freenix/metzprotocol.html">http://www.usenix.org/publications/library/proceedings/usenix2000/freenix/metzprotocol.html</a>.</p>
