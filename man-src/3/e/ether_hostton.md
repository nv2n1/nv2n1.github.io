---

title: "ether_hostton(3)"
name: "ether_hostton"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ether_hostton/"
description: "ether_aton, ether_ntoa, ether_ntohost, ether_hostton, ether_line, ether_ntoa_r, ether_aton_r – Ethernet address manipulation routines"
---

<p>ether_aton, ether_ntoa, ether_ntohost, ether_hostton, ether_line, ether_ntoa_r, ether_aton_r – Ethernet address manipulation routines</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;netinet/ether.h&gt;
char *ether_ntoa(const struct ether_addr *addr);
struct ether_addr *ether_aton(const char *asc);
int ether_ntohost(char *hostname, const struct ether_addr *addr);
int ether_hostton(const char *hostname, struct ether_addr *addr);
int ether_line(const char *line, struct ether_addr *addr,
               char *hostname);
/* GNU extensions */
char *ether_ntoa_r(const struct ether_addr *addr, char *buf);
struct ether_addr *ether_aton_r(const char *asc,
                                struct ether_addr *addr);</code></pre><h2>DESCRIPTION</h2>
<p><b>ether_aton</b>() converts the 48-bit Ethernet host address <i>asc</i> from the standard hex-digits-and-colons notation into binary data in network byte order and returns a pointer to it in a statically allocated buffer, which subsequent calls will overwrite. <b>ether_aton</b>() returns NULL if the address is invalid.</p>
<p>The <b>ether_ntoa</b>() function converts the Ethernet host address <i>addr</i> given in network byte order to a string in standard hex-digits-and-colons notation, omitting leading zeros. The string is returned in a statically allocated buffer, which subsequent calls will overwrite.</p>
<p>The <b>ether_ntohost</b>() function maps an Ethernet address to the corresponding hostname in <i>/etc/ethers</i> and returns nonzero if it cannot be found.</p>
<p>The <b>ether_hostton</b>() function maps a hostname to the corresponding Ethernet address in <i>/etc/ethers</i> and returns nonzero if it cannot be found.</p>
<p>The <b>ether_line</b>() function parses a line in <i>/etc/ethers</i> format (ethernet address followed by whitespace followed by hostname; '#' introduces a comment) and returns an address and hostname pair, or nonzero if it cannot be parsed. The buffer pointed to by <i>hostname</i> must be sufficiently long —for example, have the same length as <i>line</i>—.</p>
<p>The functions <b>ether_ntoa_r</b>() and <b>ether_aton_r</b>() are reentrant thread-safe versions of <b>ether_ntoa</b>() and <b>ether_aton</b>() respectively, and do not use static buffers.</p>
<p>The structure <i>ether_addr</i> is defined in <i>&lt;net/ethernet.h&gt;</i> as:</p>

<pre>struct ether_addr {
    uint8_t ether_addr_octet[6];
}
</pre><h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>ether_aton (), ether_ntoa ()</td> <td>Thread safety</td> <td>MT-Unsafe</td> </tr> <tr> <td>ether_ntohost (), ether_hostton (), ether_line (), ether_ntoa_r (), ether_aton_r ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>4.3BSD, SunOS.</p> <h2>BUGS</h2>
<p>In glibc 2.2.5 and earlier, the implementation of <b>ether_line</b>() is broken.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-ethers/">ethers</a></b>(5)</p>
