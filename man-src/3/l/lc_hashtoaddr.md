---
title: "lc_hashtoaddr(3)"
name: "lc_hashtoaddr"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lc_hashtoaddr/"
description: "lc_hashtoaddr – create IPv6 multicast addr from supplied hash and flags"
---

<p>lc_hashtoaddr – create IPv6 multicast addr from supplied hash and flags</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/net.h&gt;
void lc_hashtoaddr(struct in6_addr *addr, unsigned char *hash, size_t hashlen,
                   unsigned char flags);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>lc_hashtoaddr</b>() function creates and returns an IPv6 multicast address in <i>addr</i> from the supplied <i>hash</i> of length <i>hashlen</i> and <i>flags</i>.</p>
<p>The address returned in <i>addr</i> is a valid IPv6 multicast address. The first 8 bits are set to 1. The following 8 bits are set to <i>flags</i>, which should be the valid IPv6 multicast 4 bit flags field as defined in IETF RFC 4291, followed by the 4 bits for multicast scope. The first 14 bytes of <i>hash</i> are used for the remaining 14 bytes of the address.</p> <h2>RETURN VALUE</h2>
<p>The lc_hashtoaddr () function returns no value.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>lc_channel_new</b>(3), <b>lc_channel_close</b>(3), <b>lc_ctx_new</b>(3), <b>lc_socket_new</b>(3), <b>lc_channel_new</b>(3)</p>
