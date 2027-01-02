---
title: "rte_port_ring_reader_frag_params(3)"
name: "rte_port_ring_reader_frag_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_ring_reader_frag_params/"
description: "rte_port_ring_reader_frag_params"
---

<p>rte_port_ring_reader_frag_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_frag.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_ring * ring uint32_t mtu uint32_t metadata_size struct rte_mempool * pool_direct struct rte_mempool * pool_indirect</p><h2>Detailed Description</h2>
<p>ring_reader_ipv4_frag port parameters</p>
<p>Definition at line <b>35</b> of file <b>rte_port_frag.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_ring</b>* ring</h3>
<p>Underlying single consumer ring that has to be pre-initialized.</p>
<p>Definition at line <b>37</b> of file <b>rte_port_frag.h</b>.</p> <h3>uint32_t mtu</h3>
<p>Maximum Transfer Unit (MTU). Maximum IP packet size (in bytes).</p>
<p>Definition at line <b>40</b> of file <b>rte_port_frag.h</b>.</p> <h3>uint32_t metadata_size</h3>
<p>Size of application dependent meta-data stored per each input packet that has to be copied to each of the fragments originating from the same input IP datagram.</p>
<p>Definition at line <b>45</b> of file <b>rte_port_frag.h</b>.</p> <h3>struct <b>rte_mempool</b>* pool_direct</h3>
<p>Pre-initialized buffer pool used for allocating direct buffers for the output fragments.</p>
<p>Definition at line <b>49</b> of file <b>rte_port_frag.h</b>.</p> <h3>struct <b>rte_mempool</b>* pool_indirect</h3>
<p>Pre-initialized buffer pool used for allocating indirect buffers for the output fragments.</p>
<p>Definition at line <b>53</b> of file <b>rte_port_frag.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
