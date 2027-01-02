---
title: "nfq_ip_set_transport_header(3)"
name: "nfq_ip_set_transport_header"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_ip_set_transport_header/"
description: "ipv4 – IPv4 helper functions"
---

<p>ipv4 – IPv4 helper functions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Internal IP functions</p><h3>Functions</h3><pre><code>struct iphdr * nfq_ip_get_hdr (struct pkt_buff *pktb)
int nfq_ip_set_transport_header (struct pkt_buff *pktb, struct iphdr *iph)
int nfq_ip_mangle (struct pkt_buff *pktb, unsigned int dataoff, unsigned int match_offset, unsigned int match_len, const char *rep_buffer, unsigned int rep_len)
int nfq_ip_snprintf (char *buf, size_t size, const struct iphdr *iph)</code></pre> <h2>Function Documentation</h2> <h3>struct iphdr * nfq_ip_get_hdr (struct pkt_buff * pktb)</h3>
<p>nfq_ip_get_hdr - get the IPv4 header</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to user-space network packet buffer</p>
<p><b>Returns</b></p>
<p>validated pointer to the IPv4 header or NULL if IP is malformed or not version 4</p>
<p>Many programs will not need to call this function. A possible use is to determine the layer 4 protocol. The validation is that the buffer is big enough for the declared lengths in the header, i.e. an extra check for packet truncation.</p>
<p>Definition at line <b>40</b> of file <b>ipv4.c</b>.</p> <h3>int nfq_ip_mangle (struct pkt_buff * pktb, unsigned int dataoff, unsigned int match_offset, unsigned int match_len, const char * rep_buffer, unsigned int rep_len)</h3>
<p>nfq_ip_mangle - mangle IPv4 packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to user-space network packet buffer
<br/>
<i>dataoff</i> Offset to layer 4 header, or zero to mangle IP header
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
<p>This function updates the IPv4 length if necessary and recalculates the IPv4 checksum.</p>
<p>Definition at line <b>127</b> of file <b>ipv4.c</b>.</p> <h3>int nfq_ip_set_transport_header (struct pkt_buff * pktb, struct iphdr * iph)</h3>
<p>nfq_ip_set_transport_header - set the <b>transport_header</b> field in <b>pktb</b></p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to user-space network packet buffer
<br/>
<i>iph</i> Pointer to the IPv4 header</p>
<p><b>Returns</b></p>
<p>0 on success or -1 if a minimal validation check fails</p>
<p><b>Note</b></p>
<p>Most programs should call <b>nfq_ip_set_transport_header</b> as soon as possible, since most layer 4 helper functions assume the <b>transport_header</b> field is valid.</p>
<p>Definition at line <b>73</b> of file <b>ipv4.c</b>.</p> <h3>int nfq_ip_snprintf (char * buf, size_t size, const struct iphdr * iph)</h3>
<p>nfq_pkt_snprintf_ip - print IPv4 header into buffer in iptables LOG format</p>
<p><b>Parameters</b></p>
<p><i>buf</i> Pointer to buffer that will be used to print the header
<br/>
<i>size</i> Size of the buffer (or remaining room in it)
<br/>
<i>iph</i> Pointer to a valid IPv4 header</p>
<p><b>Returns</b></p>
<p>same as snprintf</p>
<p><b>See also</b></p>
<p><b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3)</p>
<p>Definition at line <b>153</b> of file <b>ipv4.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
