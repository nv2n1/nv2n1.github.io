---

title: "byteorder(3)"
name: "byteorder"
section: "3"
letter: "b"
url: "/docs/linux/man/3-byteorder/"
description: "htonl, htons, ntohl, ntohs – convert values between host and network byte order"
---

<p>htonl, htons, ntohl, ntohs – convert values between host and network byte order</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;arpa/inet.h&gt;
uint32_t htonl(uint32_t hostlong);
uint16_t htons(uint16_t hostshort);
uint32_t ntohl(uint32_t netlong);
uint16_t ntohs(uint16_t netshort);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>htonl</b>() function converts the unsigned integer <i>hostlong</i> from host byte order to network byte order.</p>
<p>The <b>htons</b>() function converts the unsigned short integer <i>hostshort</i> from host byte order to network byte order.</p>
<p>The <b>ntohl</b>() function converts the unsigned integer <i>netlong</i> from network byte order to host byte order.</p>
<p>The <b>ntohs</b>() function converts the unsigned short integer <i>netshort</i> from network byte order to host byte order.</p>
<p>On the i386 the host byte order is Least Significant Byte first, whereas the network byte order, as used on the Internet, is Most Significant Byte first.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>htonl (), htons (), ntohl (), ntohs ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bswap/">bswap</a></b>(3), <b><a href="/docs/linux/man/3-endian/">endian</a></b>(3), <b><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></b>(3), <b><a href="/docs/linux/man/3-getservent/">getservent</a></b>(3)</p>
