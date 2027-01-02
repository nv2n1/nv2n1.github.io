---
title: "pktb_transport_header(3)"
name: "pktb_transport_header"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pktb_transport_header/"
description: "otherfns – Other functions"
---

<p>otherfns – Other functions</p> <h2>SYNOPSIS</h2>
<h3>Topics</h3><p>Internal functions</p><h3>Functions</h3><pre><code>unsigned int pktb_tailroom (struct pkt_buff *pktb)
uint8_t * pktb_mac_header (struct pkt_buff *pktb)
uint8_t * pktb_network_header (struct pkt_buff *pktb)
uint8_t * pktb_transport_header (struct pkt_buff *pktb)</code></pre><h2>Detailed Description</h2>
<p>The library provides a number of other functions which many user-space programs will never need. These divide into 2 groups: <br/>
</p>
<dl> 
<dt>1.</dt> 
<dd>Functions to get values of members of opaque <b>struct pktbuff</b>, described below  </dd> 
<dt>2.</dt> 
<dd>Internal functions, described in Module <b>Internal functions</b></dd>
</dl> <h2>Function Documentation</h2> <h3>uint8_t * pktb_mac_header (struct pkt_buff * pktb)</h3>
<p>pktb_mac_header - get address of layer 2 header (if any)</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer</p>
<p><b>Returns</b></p>
<p>Pointer to MAC header or NULL if no such header present.
<br/>
Only packet buffers in family <b>AF_BRIDGE</b> have a non-NULL MAC header.</p>
<p>Definition at line <b>233</b> of file <b>pktbuff.c</b>.</p> <h3>uint8_t * pktb_network_header (struct pkt_buff * pktb)</h3>
<p>pktb_network_header - get address of layer 3 header</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer</p>
<p><b>Returns</b></p>
<p>Pointer to layer 3 header or NULL if the packet buffer was created with an unsupported family</p>
<p>Definition at line <b>245</b> of file <b>pktbuff.c</b>.</p> <h3>unsigned int pktb_tailroom (struct pkt_buff * pktb)</h3>
<p>pktb_tailroom - get room available for packet expansion</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer</p>
<p><b>Returns</b></p>
<p>room in bytes after the tail of the packet buffer
<br/>
This starts off as the <b>extra</b> argument to <b>pktb_alloc()</b>. Programmers should ensure this <b>extra</b> argument is sufficient for any packet mangle, as packet buffers cannot be expanded dynamically.</p>
<p>Definition at line <b>220</b> of file <b>pktbuff.c</b>.</p> <h3>uint8_t * pktb_transport_header (struct pkt_buff * pktb)</h3>
<p>pktb_transport_header - get address of layer 4 header (if known)</p>
<p><b>Parameters</b></p>
<p><i>pktb</i> Pointer to userspace packet buffer</p>
<p><b>Returns</b></p>
<p>Pointer to layer 4 header or NULL if not (yet) set</p>
<p><b>Note</b></p>
<p>Unlike the lower-level headers, it is the programmer's responsibility to create the level 4 (transport) header pointer by caling e.g. <b>nfq_ip_set_transport_header()</b></p>
<p>Definition at line <b>260</b> of file <b>pktbuff.c</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for libnetfilter_queue from the source code.</p>
