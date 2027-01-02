---
title: "rte_port_sym_crypto_writer_params(3)"
name: "rte_port_sym_crypto_writer_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_sym_crypto_writer_params/"
description: "rte_port_sym_crypto_writer_params"
---

<p>rte_port_sym_crypto_writer_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_sym_crypto.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t cryptodev_id uint16_t queue_id uint16_t crypto_op_offset uint32_t tx_burst_sz</p><h2>Detailed Description</h2>
<p>Crypto_writer port parameters.</p>
<p>Definition at line <b>50</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t cryptodev_id</h3>
<p>Target cryptodev ID.</p>
<p>Definition at line <b>52</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h3>uint16_t queue_id</h3>
<p>Target cryptodev Queue Pair ID.</p>
<p>Definition at line <b>55</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h3>uint16_t crypto_op_offset</h3>
<p>offset to <b>rte_crypto_op</b> in the mbufs.</p>
<p>Definition at line <b>58</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h3>uint32_t tx_burst_sz</h3>
<p>Burst size to crypto interface.</p>
<p>Definition at line <b>61</b> of file <b>rte_port_sym_crypto.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
