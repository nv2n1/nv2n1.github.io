---
title: "nfq_tcp_get_payload_len(3)"
name: "nfq_tcp_get_payload_len"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nfq_tcp_get_payload_len/"
description: "tcp – TCP helper functions"
---

<p>tcp – TCP helper functions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Internal TCP functions</p><h3>Functions</h3><pre><code>struct tcphdr * nfq_tcp_get_hdr (struct pkt_buff *pktb)
void * nfq_tcp_get_payload (struct tcphdr *tcph, struct pkt_buff *pktb)
unsigned int nfq_tcp_get_payload_len (struct tcphdr *tcph, struct pkt_buff *pktb)
int nfq_tcp_snprintf (char *buf, size_t size, const struct tcphdr *tcph)
int nfq_tcp_mangle_ipv4 (struct pkt_buff *pktb, unsigned int match_offset, unsigned int match_len, const char *rep_buffer, unsigned int rep_len)
int nfq_tcp_mangle_ipv6 (struct pkt_buff *pktb, unsigned int match_offset, unsigned int match_len, const char *rep_buffer, unsigned int rep_len)</code></pre> <h2>Function Documentation</h2> <h3>struct tcphdr * nfq_tcp_get_hdr (struct pkt_buff * pktb)</h3>
<p>nfq_tcp_get_hdr - get the TCP header</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> pointer to user-space network packet buffer</p>
<p><b>Returns</b></p>
<p>validated pointer to the TCP header or NULL if the TCP header was not set or if a minimal length check fails.</p>
<p><b>Note</b></p>
<p>You have to call <b>nfq_ip_set_transport_header()</b> or <b>nfq_ip6_set_transport_header()</b> first to set the TCP header.</p>
<p>Definition at line <b>43</b> of file <b>tcp.c</b>.</p> <h3>void * nfq_tcp_get_payload (struct tcphdr * tcph, struct pkt_buff * pktb)</h3>
<p>nfq_tcp_get_payload - get the TCP packet payload</p>
<p><b>Parameters</b></p>
<p><i>tcph</i> pointer to the TCP header
<br/>
<i>pktb</i> pointer to user-space network packet buffer</p>
<p><b>Returns</b></p>
<p>Pointer to the TCP payload, or NULL if malformed TCP packet.</p>
<p>Definition at line <b>62</b> of file <b>tcp.c</b>.</p> <h3>unsigned int nfq_tcp_get_payload_len (struct tcphdr * tcph, struct pkt_buff * pktb)</h3>
<p>nfq_tcp_get_payload_len - get the tcp packet payload</p>
<p><b>Parameters</b></p>
<p><i>tcph</i> pointer to the TCP header
<br/>
<i>pktb</i> pointer to user-space network packet buffer</p>
<p><b>Returns</b></p>
<p>Length of TCP payload (user data)</p>
<p>Definition at line <b>84</b> of file <b>tcp.c</b>.</p> <h3>int nfq_tcp_mangle_ipv4 (struct pkt_buff * pktb, unsigned int match_offset, unsigned int match_len, const char * rep_buffer, unsigned int rep_len)</h3>
<p>nfq_tcp_mangle_ipv4 - mangle TCP/IPv4 packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> pointer to network packet buffer
<br/>
<i>match_offset</i> offset to content that you want to mangle
<br/>
<i>match_len</i> length of the existing content you want to mangle
<br/>
<i>rep_buffer</i> pointer to data you want to use to replace current content
<br/>
<i>rep_len</i> length of data you want to use to replace current content</p>
<p><b>Returns</b></p>
<p>1 for success and 0 for failure. See <b>pktb_mangle()</b> for failure case</p>
<p><b>Note</b></p>
<p>This function updates the IPv4 length and recalculates the IPv4 &amp; TCP checksums for you.</p>
<p><b>Warning</b></p>
<p>After changing the length of a TCP message, the application will need to mangle sequence numbers in both directions until another change puts them in sync again</p>
<p>Definition at line <b>219</b> of file <b>tcp.c</b>.</p> <h3>int nfq_tcp_mangle_ipv6 (struct pkt_buff * pktb, unsigned int match_offset, unsigned int match_len, const char * rep_buffer, unsigned int rep_len)</h3>
<p>nfq_tcp_mangle_ipv6 - Mangle TCP/IPv6 packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to network packet buffer
<br/>
<i>match_offset</i> Offset from start of TCP data of content that you want to mangle
<br/>
<i>match_len</i> Length of the existing content you want to mangle
<br/>
<i>rep_buffer</i> Pointer to data you want to use to replace current content
<br/>
<i>rep_len</i> Length of data you want to use to replace current content</p>
<p><b>Returns</b></p>
<p>1 for success and 0 for failure. See <b>pktb_mangle()</b> for failure case</p>
<p><b>Note</b></p>
<p>This function updates the IPv6 length and recalculates the TCP checksum for you.</p>
<p><b>Warning</b></p>
<p>After changing the length of a TCP message, the application will need to mangle sequence numbers in both directions until another change puts them in sync again</p>
<p>Definition at line <b>254</b> of file <b>tcp.c</b>.</p> <h3>int nfq_tcp_snprintf (char * buf, size_t size, const struct tcphdr * tcph)</h3>
<p>nfq_pkt_snprintf_tcp_hdr - print tcp header into one buffer in a humnan readable way</p>
<p><b>Parameters</b></p>
<p><i>buf</i> pointer to buffer that is used to print the object
<br/>
<i>size</i> size of the buffer (or remaining room in it).
<br/>
<i>tcph</i> pointer to a valid tcp header.</p>
<p><b>Returns</b></p>
<p>Same as <b>snprintf</b></p>
<p><b>See also</b></p>
<p><b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3)</p>
<p>Definition at line <b>160</b> of file <b>tcp.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
