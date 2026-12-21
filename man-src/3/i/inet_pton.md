---

title: "inet_pton(3)"
name: "inet_pton"
section: "3"
letter: "i"
url: "/docs/linux/man/3-inet_pton/"
description: "inet_pton – convert IPv4 and IPv6 addresses from text to binary form"
---

<p>inet_pton – convert IPv4 and IPv6 addresses from text to binary form</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;arpa/inet.h&gt;
int inet_pton(int af, const char *restrict src, void *restrict dst);</code></pre><h2>DESCRIPTION</h2>
<p>This function converts the character string <i>src</i> into a network address structure in the <i>af</i> address family, then copies the network address structure to <i>dst</i>. The <i>af</i> argument must be either <b>AF_INET</b> or <b>AF_INET6</b>. <i>dst</i> is written in network byte order.</p>
<p>The following address families are currently supported:</p>
<dl> 
<dt><b>AF_INET</b></dt> 
<dd><i>src</i> points to a character string containing an IPv4 network address in dotted-decimal format, &quot;<i>ddd.ddd.ddd.ddd</i>&quot;, where <i>ddd</i> is a decimal number of up to three digits in the range 0 to 255. The address is converted to a <i>struct in_addr</i> and copied to <i>dst</i>, which must be <i>sizeof(struct in_addr)</i> (4) bytes (32 bits) long.</dd> 
<dt><b>AF_INET6</b></dt> 
<dd><i>src</i> points to a character string containing an IPv6 network address. The address is converted to a <i>struct in6_addr</i> and copied to <i>dst</i>, which must be <i>sizeof(struct in6_addr)</i> (16) bytes (128 bits) long. The allowed formats for IPv6 addresses follow these rules:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The preferred format is <i>x:x:x:x:x:x:x:x</i>. This form consists of eight hexadecimal numbers, each of which expresses a 16-bit value (i.e., each <i>x</i> can be up to 4 hex digits).</dd> 
<dt>•</dt> 
<dd>A series of contiguous zero values in the preferred format can be abbreviated to <i>::</i>. Only one instance of <i>::</i> can occur in an address. For example, the loopback address <i>0:0:0:0:0:0:0:1</i> can be abbreviated as <i>::1</i>. The wildcard address, consisting of all zeros, can be written as <i>::</i>.</dd> 
<dt>•</dt> 
<dd>An alternate format is useful for expressing IPv4-mapped IPv6 addresses. This form is written as <i>x:x:x:x:x:x:d.d.d.d</i>, where the six leading <i>x</i>s are hexadecimal values that define the six most-significant 16-bit pieces of the address (i.e., 96 bits), and the <i>d</i>s express a value in dotted-decimal notation that defines the least significant 32 bits of the address. An example of such an address is <i>::FFFF:204.152.189.116</i>.</dd>
<dd>See RFC 2373 for further details on the representation of IPv6 addresses.</dd></dl> <h2>RETURN VALUE</h2>
<p><b>inet_pton</b>() returns 1 on success (network address was successfully converted). 0 is returned if <i>src</i> does not contain a character string representing a valid network address in the specified address family. If <i>af</i> does not contain a valid address family, -1 is returned and <i>errno</i> is set to <b>EAFNOSUPPORT</b>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>inet_pton ()</td> <td>Thread safety</td> <td>MT-Safe locale</td> </tr>
</table> <h2>VERSIONS</h2>
<p>Unlike <b><a href="/docs/linux/man/3-inet_aton/">inet_aton</a></b>(3) and <b><a href="/docs/linux/man/3-inet_addr/">inet_addr</a></b>(3), <b>inet_pton</b>() supports IPv6 addresses. On the other hand, <b>inet_pton</b>() accepts only IPv4 addresses in dotted-decimal notation, whereas <b><a href="/docs/linux/man/3-inet_aton/">inet_aton</a></b>(3) and <b><a href="/docs/linux/man/3-inet_addr/">inet_addr</a></b>(3) allow the more general numbers-and-dots notation (hexadecimal and octal number formats, and formats that don't require all four bytes to be explicitly written). For an interface that handles both IPv6 addresses, and IPv4 addresses in numbers-and-dots notation, see <b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3).</p> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>BUGS</h2>
<p><b>AF_INET6</b> does not recognize IPv4 addresses. An explicit IPv4-mapped IPv6 address must be supplied in <i>src</i> instead.</p> <h2>EXAMPLES</h2>
<p>The program below demonstrates the use of <b>inet_pton</b>() and <b><a href="/docs/linux/man/3-inet_ntop/">inet_ntop</a></b>(3). Here are some example runs:</p>

<pre>$<b> ./a.out i6 0:0:0:0:0:0:0:0</b>
::
$<b> ./a.out i6 1:0:0:0:0:0:0:8</b>
1::8
$<b> ./a.out i6 0:0:0:0:0:FFFF:204.152.189.116</b>
::ffff:204.152.189.116
</pre><h3>Program source</h3>

<pre>#include &lt;arpa/inet.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;
#define streq(...)  (strcmp(__VA_ARGS__) == 0)
int
main(int argc, char *argv[])
{
    unsigned char buf[sizeof(struct in6_addr)];
    int domain, s;
    char str[INET6_ADDRSTRLEN];
    if (argc != 3) {
        fprintf(stderr, &quot;Usage: %s {i4|i6|&lt;num&gt;} string\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    domain = streq(argv[1], &quot;i4&quot;) ? AF_INET :
             streq(argv[1], &quot;i6&quot;) ? AF_INET6 : atoi(argv[1]);
    s = inet_pton(domain, argv[2], buf);
    if (s &lt;= 0) {
        if (s == 0)
            fprintf(stderr, &quot;Not in presentation format&quot;);
        else
            perror(&quot;inet_pton&quot;);
        exit(EXIT_FAILURE);
    }
    if (inet_ntop(domain, buf, str, INET6_ADDRSTRLEN) == NULL) {
        perror(&quot;inet_ntop&quot;);
        exit(EXIT_FAILURE);
    }
    printf(&quot;%s\n&quot;, str);
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getaddrinfo/">getaddrinfo</a></b>(3), <b><a href="/docs/linux/man/3-inet/">inet</a></b>(3), <b><a href="/docs/linux/man/3-inet_ntop/">inet_ntop</a></b>(3)</p>
