---
title: "rte_port_ring_reader_ipv6_frag_ops(3)"
name: "rte_port_ring_reader_ipv6_frag_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_ring_reader_ipv6_frag_ops/"
description: "rte_port_frag.h"
---

<p>rte_port_frag.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include 'rte_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_ring_reader_frag_params</p><h3>Variables</h3><p>struct rte_port_in_ops rte_port_ring_reader_ipv4_frag_ops struct rte_port_in_ops rte_port_ring_reader_ipv6_frag_ops</p><h2>Detailed Description</h2>
<p>RTE Port for IPv4 Fragmentation</p>

<p>This port is built on top of pre-initialized single consumer <b>rte_ring</b>. In order to minimize the amount of packets stored in the ring at any given time, the IP fragmentation functionality is executed on ring read operation, hence this port is implemented as an input port. A regular ring_writer port can be created to write to the same ring.</p>

<p>The packets written to the ring are either complete IP datagrams or jumbo frames (i.e. IP packets with length bigger than provided MTU value). The packets read from the ring are all non-jumbo frames. The complete IP datagrams written to the ring are not changed. The jumbo frames are fragmented into several IP packets with length less or equal to MTU.</p>
<p>Definition in file <b>rte_port_frag.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_port_in_ops</b> rte_port_ring_reader_ipv4_frag_ops [extern]</h3>
<p>ring_reader_ipv4_frag port operations</p> <h3>struct <b>rte_port_in_ops</b> rte_port_ring_reader_ipv6_frag_ops [extern]</h3>
<p>ring_reader_ipv6_frag port operations</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
