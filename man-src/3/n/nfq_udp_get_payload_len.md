---
title: "nfq_udp_get_payload_len(3)"
name: "nfq_udp_get_payload_len"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_udp_get_payload_len/"
description: "udp – UDP helper functions"
---

<p>udp – UDP helper functions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Internal UDP functions</p><h3>Functions</h3><pre><code>struct udphdr * nfq_udp_get_hdr (struct pkt_buff *pktb)
void * nfq_udp_get_payload (struct udphdr *udph, struct pkt_buff *pktb)
unsigned int nfq_udp_get_payload_len (struct udphdr *udph, struct pkt_buff *pktb)
int nfq_udp_mangle_ipv4 (struct pkt_buff *pktb, unsigned int match_offset, unsigned int match_len, const char *rep_buffer, unsigned int rep_len)
int nfq_udp_mangle_ipv6 (struct pkt_buff *pktb, unsigned int match_offset, unsigned int match_len, const char *rep_buffer, unsigned int rep_len)
int nfq_udp_snprintf (char *buf, size_t size, const struct udphdr *udph)</code></pre> <h2>Function Documentation</h2> <h3>struct udphdr * nfq_udp_get_hdr (struct pkt_buff * pktb)</h3>
<p>nfq_udp_get_hdr - get the UDP header.</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace network packet buffer</p>
<p><b>Returns</b></p>
<p>validated pointer to the UDP header or NULL if the UDP header was not set or if a minimal length check fails.</p>
<p><b>Note</b></p>
<p>You have to call <b>nfq_ip_set_transport_header()</b> or <b>nfq_ip6_set_transport_header()</b> first to set the UDP header.</p>
<p>Definition at line <b>43</b> of file <b>udp.c</b>.</p> <h3>void * nfq_udp_get_payload (struct udphdr * udph, struct pkt_buff * pktb)</h3>
<p>nfq_udp_get_payload - get the UDP packet payload.</p>
<p><b>Parameters</b></p>
<p><i>udph</i> Pointer to UDP header
<br/>
<i>pktb</i> Pointer to userspace network packet buffer</p>
<p><b>Returns</b></p>
<p>Pointer to the UDP payload, or NULL if malformed UDP packet.</p>
<p>Definition at line <b>62</b> of file <b>udp.c</b>.</p> <h3>unsigned int nfq_udp_get_payload_len (struct udphdr * udph, struct pkt_buff * pktb)</h3>
<p>nfq_udp_get_payload_len - get the udp packet payload.</p>
<p><b>Parameters</b></p>
<p><i>udph</i> Pointer to UDP header
<br/>
<i>pktb</i> Pointer to userspace network packet buffer</p>
<p><b>Returns</b></p>
<p>Length of UDP payload (user data)</p>
<p>Definition at line <b>84</b> of file <b>udp.c</b>.</p> <h3>int nfq_udp_mangle_ipv4 (struct pkt_buff * pktb, unsigned int match_offset, unsigned int match_len, const char * rep_buffer, unsigned int rep_len)</h3>
<p>nfq_udp_mangle_ipv4 - Mangle UDP/IPv4 packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to network packet buffer
<br/>
<i>match_offset</i> Offset from start of UDP data of content that you want to mangle
<br/>
<i>match_len</i> Length of the existing content you want to mangle
<br/>
<i>rep_buffer</i> Pointer to data you want to use to replace current content
<br/>
<i>rep_len</i> Length of data you want to use to replace current content</p>
<p><b>Returns</b></p>
<p>1 for success and 0 for failure. See <b>pktb_mangle()</b> for failure case</p>
<p><b>Note</b></p>
<p>This function updates the IPv4 and UDP lengths and recalculates their checksums for you.</p>
<p>Definition at line <b>150</b> of file <b>udp.c</b>.</p> <h3>int nfq_udp_mangle_ipv6 (struct pkt_buff * pktb, unsigned int match_offset, unsigned int match_len, const char * rep_buffer, unsigned int rep_len)</h3>
<p>nfq_udp_mangle_ipv6 - Mangle UDP/IPv6 packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to network packet buffer
<br/>
<i>match_offset</i> Offset from start of UDP data of content that you want to mangle
<br/>
<i>match_len</i> Length of the existing content you want to mangle
<br/>
<i>rep_buffer</i> Pointer to data you want to use to replace current content
<br/>
<i>rep_len</i> Length of data you want to use to replace current content</p>
<p><b>Returns</b></p>
<p>1 for success and 0 for failure. See <b>pktb_mangle()</b> for failure case</p>
<p><b>Note</b></p>
<p>This function updates the IPv6 and UDP lengths and recalculates the UDP checksum for you.</p>
<p>Definition at line <b>184</b> of file <b>udp.c</b>.</p> <h3>int nfq_udp_snprintf (char * buf, size_t size, const struct udphdr * udph)</h3>
<p>nfq_pkt_snprintf_udp_hdr - print udp header into one buffer in a humnan readable way</p>
<p><b>Parameters</b></p>
<p><i>buf</i> pointer to buffer that is used to print the object
<br/>
<i>size</i> size of the buffer (or remaining room in it).
<br/>
<i>udph</i> pointer to a valid udp header.</p>
<p><b>Returns</b></p>
<p>The number of characters notionally written (excluding trailing NUL)</p>
<p><b>See also</b></p>
<p><b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3)</p>
<p>Definition at line <b>220</b> of file <b>udp.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
