---
title: "rte_port_ring_writer_ipv6_ras_ops(3)"
name: "rte_port_ring_writer_ipv6_ras_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_ring_writer_ipv6_ras_ops/"
description: "rte_port_ras.h"
---

<p>rte_port_ras.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include 'rte_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_ring_writer_ras_params</p><h3>Variables</h3><p>struct rte_port_out_ops rte_port_ring_writer_ipv4_ras_ops struct rte_port_out_ops rte_port_ring_writer_ipv6_ras_ops</p><h2>Detailed Description</h2>
<p>RTE Port for IPv4 Reassembly</p>

<p>This port is built on top of pre-initialized single producer <b>rte_ring</b>. In order to minimize the amount of packets stored in the ring at any given time, the IP reassembly functionality is executed on ring write operation, hence this port is implemented as an output port. A regular ring_reader port can be created to read from the same ring.</p>

<p>The packets written to the ring are either complete IP datagrams or IP fragments. The packets read from the ring are all complete IP datagrams, either jumbo frames (i.e. IP packets with length bigger than MTU) or not. The complete IP datagrams written to the ring are not changed. The IP fragments written to the ring are first reassembled and into complete IP datagrams or dropped on error or IP reassembly time-out.</p>
<p>Definition in file <b>rte_port_ras.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_port_out_ops</b> rte_port_ring_writer_ipv4_ras_ops [extern]</h3>
<p>ring_writer_ipv4_ras port operations</p> <h3>struct <b>rte_port_out_ops</b> rte_port_ring_writer_ipv6_ras_ops [extern]</h3>
<p>ring_writer_ipv6_ras port operations</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
