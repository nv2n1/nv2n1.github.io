---
title: "pktb_mangled(3)"
name: "pktb_mangled"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pktb_mangled/"
description: "pktbuff – User-space network packet buffer"
---

<p>pktbuff – User-space network packet buffer</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Other functions</p><h3>Functions</h3><pre><code>struct pkt_buff * pktb_alloc (int family, void *data, size_t len, size_t extra)
uint8_t * pktb_data (struct pkt_buff *pktb)
uint32_t pktb_len (struct pkt_buff *pktb)
void pktb_free (struct pkt_buff *pktb)
int pktb_mangle (struct pkt_buff *pktb, int dataoff, unsigned int match_offset, unsigned int match_len, const char *rep_buffer, unsigned int rep_len)
bool pktb_mangled (const struct pkt_buff *pktb)</code></pre><h2>Detailed Description</h2>
<p>This library provides the user-space network packet buffer. This abstraction is strongly inspired by Linux kernel network buffer, the so-called sk_buff.</p> <h2>Function Documentation</h2> <h3>struct pkt_buff * pktb_alloc (int family, void * data, size_t len, size_t extra)</h3>
<p>pktb_alloc - allocate a new packet buffer</p>
<p><b>Parameters</b></p>
<p><i>family</i> Indicate what family. Currently supported families are AF_BRIDGE, AF_INET &amp; AF_INET6.
<br/>
<i>data</i> Pointer to packet data
<br/>
<i>len</i> Packet length
<br/>
<i>extra</i> Extra memory in the tail to be allocated (for mangling)</p>
<p>This function returns a packet buffer that contains the packet data and some extra memory room in the tail (if requested).</p>

<p><b>Returns</b></p>
<p>Pointer to a new userspace packet buffer or NULL on failure.</p>
<p><b>Errors</b></p>
<p><b>ENOMEM</b> From <b>calloc</b>()
<br/>
<b>EPROTONOSUPPORT</b> <i>family</i> was <b>AF_BRIDGE</b> and this is not an IP packet (v4 or v6)</p>
<p><b>See also</b></p>
<p><b><a href="/docs/linux/man/3-calloc/">calloc</a></b>(3)</p>
<p>Definition at line <b>52</b> of file <b>pktbuff.c</b>.</p> <h3>uint8_t * pktb_data (struct pkt_buff * pktb)</h3>
<p>pktb_data - get pointer to network packet</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer</p>
<p><b>Returns</b></p>
<p>Pointer to start of network packet data within <b>pktb</b></p>
<p><b></b></p>
<p>It is appropriate to use <i>pktb_data</i> as the second argument of <b>nfq_nlmsg_verdict_put_pkt()</b></p>
<p>Definition at line <b>105</b> of file <b>pktbuff.c</b>.</p> <h3>void pktb_free (struct pkt_buff * pktb)</h3>
<p>pktb_free - release packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer</p>
<p>Definition at line <b>129</b> of file <b>pktbuff.c</b>.</p> <h3>uint32_t pktb_len (struct pkt_buff * pktb)</h3>
<p>pktb_len - get length of packet buffer</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer</p>
<p><b>Returns</b></p>
<p>Length of packet contained within <b>pktb</b></p>
<p><b></b></p>
<p>It is appropriate to use <i>pktb_len</i> as the third argument of <b>nfq_nlmsg_verdict_put_pkt()</b></p>
<p>Definition at line <b>119</b> of file <b>pktbuff.c</b>.</p> <h3>int pktb_mangle (struct pkt_buff * pktb, int dataoff, unsigned int match_offset, unsigned int match_len, const char * rep_buffer, unsigned int rep_len)</h3>
<p>pktb_mangle - adjust contents of a packet</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer
<br/>
<i>dataoff</i> Supplementary offset, usually offset from layer 3 (IP) header to the layer 4 (TCP or UDP) header. Specify zero to access the layer 3 header. If <b>pktb</b> was created in family <b>AF_BRIDGE</b>, specify <b>-ETH_HLEN</b> (a negative offset) to access the layer 2 (MAC) header.
<br/>
<i>match_offset</i> Further offset to content that you want to mangle
<br/>
<i>match_len</i> Length of the existing content you want to mangle
<br/>
<i>rep_buffer</i> Pointer to data you want to use to replace current content
<br/>
<i>rep_len</i> Length of data you want to use to replace current content</p>
<p><b>Returns</b></p>
<p>1 for success and 0 for failure. Failure will occur if the <b>extra</b> argument to the <b>pktb_alloc()</b> call that created <b>pktb</b> is less than the excess of <b>rep_len</b> over <b>match_len</b></p>
<p><b>Warning</b></p>
<p>pktb_mangle does not update any checksums. Developers should use the appropriate mangler for the protocol level: <b>nfq_ip_mangle()</b>, <b>nfq_tcp_mangle_ipv4()</b> or <b>nfq_udp_mangle_ipv4()</b>. IPv6 versions are planned.
<br/>
It is appropriate to use pktb_mangle to change the MAC header.</p>
<p>Definition at line <b>314</b> of file <b>pktbuff.c</b>.</p> <h3>bool pktb_mangled (const struct pkt_buff * pktb)</h3>
<p>pktb_mangled - test whether packet has been mangled</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer</p>
<p><b>Returns</b></p>
<p><b>true</b> if packet has been mangled (modified), else <b>false</b></p>
<p><b></b></p>
<p>When assembling a verdict, it is not necessary to return the contents of un-modified packets. Use <i>pktb_mangled</i> to decide whether packet contents need to be returned.</p>
<p>Definition at line <b>359</b> of file <b>pktbuff.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
