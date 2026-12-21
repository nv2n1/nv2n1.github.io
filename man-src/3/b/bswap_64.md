---

title: "bswap_64(3)"
name: "bswap_64"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bswap_64/"
description: "bswap_16, bswap_32, bswap_64 – byte swap"
---

<p>bswap_16, bswap_32, bswap_64 – byte swap</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;byteswap.h&gt;
uint16_t bswap_16(uint16_t x);
uint32_t bswap_32(uint32_t x);
uint64_t bswap_64(uint64_t x);</code></pre><h2>DESCRIPTION</h2>
<p>These functions return a value in which the order of the bytes in their 2-, 4-, or 8-byte arguments is reversed.</p> <h2>RETURN VALUE</h2>
<p>These functions return the value of their argument with the bytes reversed.</p> <h2>ERRORS</h2>
<p>These functions always succeed.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>EXAMPLES</h2>
<p>The program below swaps the bytes of the 8-byte integer supplied as its command-line argument. The following shell session demonstrates the use of the program:</p>

<pre>$<b> ./a.out 0x0123456789abcdef</b>;
0x123456789abcdef ==&gt; 0xefcdab8967452301
</pre><h3>Program source</h3>

<pre>#include &lt;byteswap.h&gt;
#include &lt;inttypes.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
int
main(int argc, char *argv[])
{
    uint64_t x;
    if (argc != 2) {
        fprintf(stderr, &quot;Usage: %s &lt;num&gt;\n&quot;, argv[0]);
        exit(EXIT_FAILURE);
    }
    x = strtoull(argv[1], NULL, 0);
    printf(&quot;%#w64x ==&gt; %#w64x\n&quot;, x, bswap_64(x));
    exit(EXIT_SUCCESS);
}
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-byteorder/">byteorder</a></b>(3), <b><a href="/docs/linux/man/3-endian/">endian</a></b>(3)</p>
