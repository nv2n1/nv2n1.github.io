---
title: "rte_gso_ctx(3)"
name: "rte_gso_ctx"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gso_ctx/"
description: "rte_gso_ctx"
---

<p>rte_gso_ctx</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gso.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_mempool * direct_pool struct rte_mempool * indirect_pool uint64_t flag uint32_t gso_types uint16_t gso_size</p><h2>Detailed Description</h2>
<p>GSO context structure.</p>
<p>Definition at line <b>37</b> of file <b>rte_gso.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_mempool</b>* direct_pool</h3>
<p>MBUF pool for allocating direct buffers, which are used to store packet headers for GSO segments.</p>
<p>Definition at line <b>38</b> of file <b>rte_gso.h</b>.</p> <h3>struct <b>rte_mempool</b>* indirect_pool</h3>
<p>MBUF pool for allocating indirect buffers, which are used to locate packet payloads for GSO segments. The indirect buffer doesn't contain any data, but simply points to an offset within the packet to segment.</p>
<p>Definition at line <b>42</b> of file <b>rte_gso.h</b>.</p> <h3>uint64_t flag</h3>
<p>flag that controls specific attributes of output segments, such as the type of IP ID generated (i.e. fixed or incremental).</p>
<p>Definition at line <b>48</b> of file <b>rte_gso.h</b>.</p> <h3>uint32_t gso_types</h3>
<p>the bit mask of required GSO types. The GSO library uses the same macros as that of describing device TX offloading capabilities (i.e. RTE_ETH_TX_OFFLOAD_*_TSO) for gso_types.</p>

<p>For example, if applications want to segment TCP/IPv4 packets, set RTE_ETH_TX_OFFLOAD_TCP_TSO in gso_types.</p>
<p>Definition at line <b>52</b> of file <b>rte_gso.h</b>.</p> <h3>uint16_t gso_size</h3>
<p>maximum size of an output GSO segment, including packet header and payload, measured in bytes. Must exceed RTE_GSO_SEG_SIZE_MIN.</p>
<p>Definition at line <b>61</b> of file <b>rte_gso.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
