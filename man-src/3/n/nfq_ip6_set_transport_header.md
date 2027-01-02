---
title: "nfq_ip6_set_transport_header(3)"
name: "nfq_ip6_set_transport_header"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_ip6_set_transport_header/"
description: "ipv6 – IPv6 helper functions"
---

<p>ipv6 – IPv6 helper functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>struct ip6_hdr * nfq_ip6_get_hdr (struct pkt_buff *pktb)
int nfq_ip6_set_transport_header (struct pkt_buff *pktb, struct ip6_hdr *ip6h, uint8_t target)
int nfq_ip6_mangle (struct pkt_buff *pktb, unsigned int dataoff, unsigned int match_offset, unsigned int match_len, const char *rep_buffer, unsigned int rep_len)
int nfq_ip6_snprintf (char *buf, size_t size, const struct ip6_hdr *ip6h)</code></pre> <h2>Function Documentation</h2> <h3>struct ip6_hdr * nfq_ip6_get_hdr (struct pkt_buff * pktb)</h3>
<p>nfq_ip6_get_hdr - get IPv6 header</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to user-space network packet buffer</p>
<p><b>Returns</b></p>
<p>pointer to IPv6 header if a valid header found, else NULL.</p>
<p>Definition at line <b>36</b> of file <b>ipv6.c</b>.</p> <h3>int nfq_ip6_mangle (struct pkt_buff * pktb, unsigned int dataoff, unsigned int match_offset, unsigned int match_len, const char * rep_buffer, unsigned int rep_len)</h3>
<p>nfq_ip6_mangle - mangle IPv6 packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to user-space network packet buffer
<br/>
<i>dataoff</i> Offset to layer 4 header
<br/>
<i>match_offset</i> Offset to content that you want to mangle
<br/>
<i>match_len</i> Length of the existing content you want to mangle
<br/>
<i>rep_buffer</i> Pointer to data you want to use to replace current content
<br/>
<i>rep_len</i> Length of data you want to use to replace current content</p>
<p><b>Returns</b></p>
<p>1 for success and 0 for failure. See <b>pktb_mangle()</b> for failure case</p>
<p><b>Note</b></p>
<p>This function updates the IPv6 length (if necessary)</p>
<p>Definition at line <b>131</b> of file <b>ipv6.c</b>.</p> <h3>int nfq_ip6_set_transport_header (struct pkt_buff * pktb, struct ip6_hdr * ip6h, uint8_t target)</h3>
<p>nfq_ip6_set_transport_header - set transport header pointer for IPv6 packet</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to user-space network packet buffer
<br/>
<i>ip6h</i> Pointer to IPv6 header
<br/>
<i>target</i> Protocol number to find transport header (ie. IPPROTO_*)</p>
<p><b>Returns</b></p>
<p>1 if the protocol has been found and the transport header has been set, else 0.</p>
<p>Definition at line <b>64</b> of file <b>ipv6.c</b>.</p> <h3>int nfq_ip6_snprintf (char * buf, size_t size, const struct ip6_hdr * ip6h)</h3>
<p>nfq_ip6_snprintf - print IPv6 header into one buffer in iptables LOG format</p>
<p><b>Parameters</b></p>
<p><i>buf</i> Pointer to buffer that is used to print the object
<br/>
<i>size</i> Size of the buffer (or remaining room in it).
<br/>
<i>ip6h</i> Pointer to a valid IPv6 header.</p>
<p><b>Returns</b></p>
<p>same as snprintf</p>
<p><b>See also</b></p>
<p><b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3)</p>
<p>Definition at line <b>158</b> of file <b>ipv6.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
