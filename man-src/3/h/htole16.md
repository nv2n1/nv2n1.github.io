---

title: "htole16(3)"
name: "htole16"
section: "3"
letter: "h"
url: "/docs/linux/man/3-htole16/"
description: "htobe16, htole16, be16toh, le16toh, htobe32, htole32, be32toh, le32toh, htobe64, htole64, be64toh, le64toh – convert values between host and big-/little-endian byte order"
---

<p>htobe16, htole16, be16toh, le16toh, htobe32, htole32, be32toh, le32toh, htobe64, htole64, be64toh, le64toh – convert values between host and big-/little-endian byte order</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;endian.h&gt;
uint16_t htobe16(uint16_t host_16bits);
uint16_t htole16(uint16_t host_16bits);
uint16_t be16toh(uint16_t big_endian_16bits);
uint16_t le16toh(uint16_t little_endian_16bits);
uint32_t htobe32(uint32_t host_32bits);
uint32_t htole32(uint32_t host_32bits);
uint32_t be32toh(uint32_t big_endian_32bits);
uint32_t le32toh(uint32_t little_endian_32bits);
uint64_t htobe64(uint64_t host_64bits);
uint64_t htole64(uint64_t host_64bits);
uint64_t be64toh(uint64_t big_endian_64bits);
uint64_t le64toh(uint64_t little_endian_64bits);</code></pre><p>Feature Test Macro Requirements for glibc (see <a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a>(7)):</p><p>htobe16(), htole16(), be16toh(), le16toh(), htobe32(), htole32(), be32toh(), le32toh(), htobe64(), htole64(), be64toh(), le64toh():</p><pre><code>    Since glibc 2.19:
        _DEFAULT_SOURCE
    In glibc up to and including 2.19:
        _BSD_SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>These functions convert the byte encoding of integer values from the byte order that the current CPU (the &quot;host&quot;) uses, to and from little-endian and big-endian byte order.</p>
<p>The number, <i>nn</i>, in the name of each function indicates the size of integer handled by the function, either 16, 32, or 64 bits.</p>
<p>The functions with names of the form &quot;htobe<i>nn</i>&quot; convert from host byte order to big-endian order.</p>
<p>The functions with names of the form &quot;htole<i>nn</i>&quot; convert from host byte order to little-endian order.</p>
<p>The functions with names of the form &quot;be<i>nn</i>toh&quot; convert from big-endian order to host byte order.</p>
<p>The functions with names of the form &quot;le<i>nn</i>toh&quot; convert from little-endian order to host byte order.</p> <h2>VERSIONS</h2>
<p>Similar functions are present on the BSDs, where the required header file is <i>&lt;sys/endian.h&gt;</i> instead of <i>&lt;endian.h&gt;</i>. Unfortunately, NetBSD, FreeBSD, and glibc haven't followed the original OpenBSD naming convention for these functions, whereby the <i>nn</i> component always appears at the end of the function name (thus, for example, in NetBSD, FreeBSD, and glibc, the equivalent of OpenBSDs &quot;betoh32&quot; is &quot;be32toh&quot;).</p> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>glibc 2.9.</p>
<p>These functions are similar to the older <b><a href="/docs/linux/man/3-byteorder/">byteorder</a></b>(3) family of functions. For example, <b>be32toh</b>() is identical to <b>ntohl</b>().</p>
<p>The advantage of the <b><a href="/docs/linux/man/3-byteorder/">byteorder</a></b>(3) functions is that they are standard functions available on all UNIX systems. On the other hand, the fact that they were designed for use in the context of TCP/IP means that they lack the 64-bit and little-endian variants described in this page.</p> <h2>EXAMPLES</h2>
<p>The program below display the results of converting an integer from host byte order to both little-endian and big-endian byte order. Since host byte order is either little-endian or big-endian, only one of these conversions will have an effect. When we run this program on a little-endian system such as x86-32, we see the following:</p>

<pre>$<b> ./a.out</b>;
x.u32 = 0x44332211
htole32(x.u32) = 0x44332211
htobe32(x.u32) = 0x11223344
</pre><h3>Program source</h3>

<pre>#include &lt;endian.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(void)
{
    union {
        uint32_t u32;
        uint8_t arr[4];
    } x;
    x.arr[0] = 0x11;	/* Lowest-address byte */
    x.arr[1] = 0x22;
    x.arr[2] = 0x33;
    x.arr[3] = 0x44;	/* Highest-address byte */
    printf(&quot;x.u32 = %#x\n&quot;, x.u32);
    printf(&quot;htole32(x.u32) = %#x\n&quot;, htole32(x.u32));
    printf(&quot;htobe32(x.u32) = %#x\n&quot;, htobe32(x.u32));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-bswap/">bswap</a></b>(3), <b><a href="/docs/linux/man/3-byteorder/">byteorder</a></b>(3)</p>
