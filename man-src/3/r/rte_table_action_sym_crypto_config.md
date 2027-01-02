---
title: "rte_table_action_sym_crypto_config(3)"
name: "rte_table_action_sym_crypto_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_sym_crypto_config/"
description: "rte_table_action_sym_crypto_config"
---

<p>rte_table_action_sym_crypto_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t cryptodev_id uint32_t op_offset struct rte_mempool * mp_create struct rte_mempool * mp_init</p><h2>Detailed Description</h2>
<p>Symmetric crypto action configuration (per table action profile).</p>
<p>Definition at line <b>729</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t cryptodev_id</h3>
<p>Target Cryptodev ID.</p>
<p>Definition at line <b>731</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t op_offset</h3>
<p>Offset to <b>rte_crypto_op</b> structure within the input packet buffer. Offset 0 points to the first byte of the MBUF structure.</p>
<p>Definition at line <b>737</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_mempool</b>* mp_create</h3>
<p>The mempool for creating cryptodev sessions.</p>
<p>Definition at line <b>740</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_mempool</b>* mp_init</h3>
<p>The mempool for initializing cryptodev sessions.</p>
<p>Definition at line <b>743</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
