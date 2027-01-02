---
title: "rte_net_make_rarp_packet(3)"
name: "rte_net_make_rarp_packet"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_net_make_rarp_packet/"
description: "rte_arp.h"
---

<p>rte_arp.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_ether.h&gt;</code></pre><h3>Functions</h3><pre><code>struct __rte_aligned (2) __rte_packed_begin rte_arp_ipv4
struct rte_mbuf * rte_net_make_rarp_packet (struct rte_mempool *mpool, const struct rte_ether_addr *mac)</code></pre><h2>Detailed Description</h2>
<p>ARP-related defines</p>
<p>Definition in file <b>rte_arp.h</b>.</p> <h2>Function Documentation</h2> <h3>struct __rte_aligned (2 )</h3>
<p>ARP header IPv4 payload.</p>

<p>ARP header. &lt; sender hardware address</p>

<p>&lt; sender IP address</p>

<p>&lt; target hardware address</p>

<p>&lt; target IP address</p>

<p>&lt; format of hardware address</p>

<p>&lt; format of protocol address</p>

<p>&lt; length of hardware address</p>

<p>&lt; length of protocol address</p>

<p>&lt; ARP opcode (command)</p>
<p>Definition at line <b>1</b> of file <b>rte_arp.h</b>.</p> <h3>struct <b>rte_mbuf</b> * rte_net_make_rarp_packet (struct <b>rte_mempool</b> * mpool, const struct rte_ether_addr * mac)</h3>
<p>Make a RARP packet based on MAC addr.</p>

<p><b>Parameters</b></p>
<p><i>mpool</i> Pointer to the <b>rte_mempool</b>
<br/>
<i>mac</i> Pointer to the MAC addr</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>RARP packet pointer on success, or NULL on error</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
