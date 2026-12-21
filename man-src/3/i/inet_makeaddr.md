---

title: "inet_makeaddr(3)"
name: "inet_makeaddr"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inet_makeaddr/"
description: "inet_aton, inet_addr, inet_network, inet_ntoa, inet_makeaddr, inet_lnaof, inet_netof – Internet address manipulation routines"
---

<p>inet_aton, inet_addr, inet_network, inet_ntoa, inet_makeaddr, inet_lnaof, inet_netof – Internet address manipulation routines</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/socket.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;arpa/inet.h&gt;
int inet_aton(const char *cp, struct in_addr *inp);
in_addr_t inet_addr(const char *cp);
in_addr_t inet_network(const char *cp);
[[deprecated]] char *inet_ntoa(struct in_addr in);
[[deprecated]] struct in_addr inet_makeaddr(in_addr_t net,
                                            in_addr_t host);
[[deprecated]] in_addr_t inet_lnaof(struct in_addr in);
[[deprecated]] in_addr_t inet_netof(struct in_addr in);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>inet_aton(), inet_ntoa():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    In glibc up to and including 2.19:
        _BSD_SOURCE || _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p><b>inet_aton</b>() converts the Internet host address <i>cp</i> from the IPv4 numbers-and-dots notation into binary form (in network byte order) and stores it in the structure that <i>inp</i> points to. <b>inet_aton</b>() returns nonzero if the address is valid, zero if not. The address supplied in <i>cp</i> can have one of the following forms:</p>
<dl> 
<dt><i>a.b.c.d</i></dt> 
<dd>Each of the four numeric parts specifies a byte of the address; the bytes are assigned in left-to-right order to produce the binary address.</dd> 
<dt><i>a.b.c</i></dt> 
<dd>Parts <i>a</i> and <i>b</i> specify the first two bytes of the binary address. Part <i>c</i> is interpreted as a 16-bit value that defines the rightmost two bytes of the binary address. This notation is suitable for specifying (outmoded) Class B network addresses.</dd> 
<dt><i>a.b</i></dt> 
<dd>Part <i>a</i> specifies the first byte of the binary address. Part <i>b</i> is interpreted as a 24-bit value that defines the rightmost three bytes of the binary address. This notation is suitable for specifying (outmoded) Class A network addresses.</dd> 
<dt><i>a</i></dt> 
<dd>The value <i>a</i> is interpreted as a 32-bit value that is stored directly into the binary address without any byte rearrangement.</dd>
</dl>
<p>In all of the above forms, components of the dotted address can be specified in decimal, octal (with a leading <i>0</i>), or hexadecimal, with a leading <i>0X</i>). Addresses in any of these forms are collectively termed <i>IPV4 numbers-and-dots notation</i>. The form that uses exactly four decimal numbers is referred to as <i>IPv4 dotted-decimal notation</i> (or sometimes: <i>IPv4 dotted-quad notation</i>).</p>
<p><b>inet_aton</b>() returns 1 if the supplied string was successfully interpreted, or 0 if the string is invalid (<b>errno</b> is <i>not</i> set on error).</p>
<p>The <b>inet_addr</b>() function converts the Internet host address <i>cp</i> from IPv4 numbers-and-dots notation into binary data in network byte order. If the input is invalid, <b>INADDR_NONE</b> (usually -1) is returned. Use of this function is problematic because -1 is a valid address (255.255.255.255). Avoid its use in favor of <b>inet_aton</b>(), <b><a href="/docs/linux/man/3-inet_pton/">inet_pton</a></b>(3), or <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), which provide a cleaner way to indicate error return.</p>
<p>The <b>inet_network</b>() function converts <i>cp</i>, a string in IPv4 numbers-and-dots notation, into a number in host byte order suitable for use as an Internet network address. On success, the converted address is returned. If the input is invalid, -1 is returned.</p>
<p>The <b>inet_ntoa</b>() function converts the Internet host address <i>in</i>, given in network byte order, to a string in IPv4 dotted-decimal notation. The string is returned in a statically allocated buffer, which subsequent calls will overwrite.</p>
<p>The <b>inet_lnaof</b>() function returns the local network address part of the Internet address <i>in</i>. The returned value is in host byte order.</p>
<p>The <b>inet_netof</b>() function returns the network number part of the Internet address <i>in</i>. The returned value is in host byte order.</p>
<p>The <b>inet_makeaddr</b>() function is the converse of <b>inet_netof</b>() and <b>inet_lnaof</b>(). It returns an Internet host address in network byte order, created by combining the network number.I net with the local address <i>host</i>, both in host byte order.</p>
<p>The structure <i>in_addr</i> as used in <b>inet_ntoa</b>(), <b>inet_makeaddr</b>(), <b>inet_lnaof</b>(), and <b>inet_netof</b>() is defined in <i>&lt;netinet/in.h&gt;</i> as:</p>

<pre>typedef uint32_t in_addr_t;
struct in_addr {
    in_addr_t s_addr;
};
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>inet_aton (), inet_addr (), inet_network (), inet_ntoa ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr> <tr> <td>inet_makeaddr (), inet_lnaof (), inet_netof ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<dl> 
<dt><b>inet_addr</b>()</dt> 
 
<dt><b>inet_ntoa</b>()</dt> 
<dd>POSIX.1-2008.</dd> 
<dt><b>inet_aton</b>()</dt> 
<dd>None.</dd>
</dl> <h2>STANDARDS</h2>
<dl> 
<dt><b>inet_addr</b>()</dt> 
 
<dt><b>inet_ntoa</b>()</dt> 
<dd>POSIX.1-2001, 4.3BSD.</dd>
</dl>
<p><b>inet_lnaof</b>(), <b>inet_netof</b>(), and <b>inet_makeaddr</b>() are legacy functions that assume they are dealing with <i>classful network addresses</i>. Classful networking divides IPv4 network addresses into host and network components at byte boundaries, as follows:</p>
<dl> 
<dt>Class A</dt> 
<dd>This address type is indicated by the value 0 in the most significant bit of the (network byte ordered) address. The network address is contained in the most significant byte, and the host address occupies the remaining three bytes.</dd> 
<dt>Class B</dt> 
<dd>This address type is indicated by the binary value 10 in the most significant two bits of the address. The network address is contained in the two most significant bytes, and the host address occupies the remaining two bytes.</dd> 
<dt>Class C</dt> 
<dd>This address type is indicated by the binary value 110 in the most significant three bits of the address. The network address is contained in the three most significant bytes, and the host address occupies the remaining byte.</dd>
</dl>
<p>Classful network addresses are now obsolete, having been superseded by Classless Inter-Domain Routing (CIDR), which divides addresses into network and host components at arbitrary bit (rather than byte) boundaries.</p> <h2>NOTES</h2>
<p>On x86 architectures, the host byte order is Least Significant Byte first (little endian), whereas the network byte order, as used on the Internet, is Most Significant Byte first (big endian).</p> <h2>EXAMPLES</h2>
<p>An example of the use of <b>inet_aton</b>() and <b>inet_ntoa</b>() is shown below. Here are some example runs:</p>

<pre>$<b> ./a.out 226.000.000.037</b>      # Last byte is in octal
226.0.0.31
$<b> ./a.out 0x7f.1         </b>      # First byte is in hex
127.0.0.1
</pre><h3>Program source</h3>

<pre>#define _DEFAULT_SOURCE
#include &lt;arpa/inet.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    struct in_addr addr;
    if (argc != 2) {
        fprintf(stderr, &quot;%s &lt;dotted-address&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    if (inet_aton(argv[1], &amp;addr) == 0) {
        fprintf(stderr, &quot;Invalid address\n&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;%s\n&quot;, inet_ntoa(addr));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-byteorder/">byteorder</a></b>(3), <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3), <b><a href="/docs/linux/man/3-getnameinfo/">getnameinfo</a></b>(3), <b><a href="/docs/linux/man/3-getnetent/">getnetent</a></b>(3), <b><a href="/docs/linux/man/3-inet_net_pton/">inet_net_pton</a></b>(3), <b><a href="/docs/linux/man/3-inet_ntop/">inet_ntop</a></b>(3), <b><a href="/docs/linux/man/3-inet_pton/">inet_pton</a></b>(3), <b><a href="/docs/linux/man/5-hosts/">hosts</a></b>(5), <b><a href="/docs/linux/man/5-networks/">networks</a></b>(5)</p>
