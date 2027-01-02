---
title: "rte_port_sym_crypto_reader_callback_fn(3)"
name: "rte_port_sym_crypto_reader_callback_fn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_sym_crypto_reader_callback_fn/"
description: "rte_port_sym_crypto.h"
---

<p>rte_port_sym_crypto.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_cryptodev.h&gt;
#include 'rte_port.h'</code></pre><h3>Data Structures</h3><p>struct rte_port_sym_crypto_reader_params struct rte_port_sym_crypto_writer_params struct rte_port_sym_crypto_writer_nodrop_params</p><h3>Typedefs</h3><pre><code>typedef void(* rte_port_sym_crypto_reader_callback_fn) (struct rte_mbuf **pkts, uint16_t n_pkts, void *arg)</code></pre><h3>Variables</h3><p>struct rte_port_in_ops rte_port_sym_crypto_reader_ops struct rte_port_out_ops rte_port_sym_crypto_writer_ops struct rte_port_out_ops rte_port_sym_crypto_writer_nodrop_ops</p><h2>Detailed Description</h2>
<p>RTE Port sym crypto Interface</p>

<p>crypto_reader: input port built on top of pre-initialized crypto interface crypto_writer: output port built on top of pre-initialized crypto interface</p>
<p>Definition in file <b>rte_port_sym_crypto.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_port_sym_crypto_reader_callback_fn) (struct <b>rte_mbuf</b> **pkts, uint16_t n_pkts, void *arg)</h3>
<p>Function prototype for reader post action.</p>
<p>Definition at line <b>27</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h2>Variable Documentation</h2> <h3>struct <b>rte_port_in_ops</b> rte_port_sym_crypto_reader_ops [extern]</h3>
<p>Crypto_reader port operations.</p> <h3>struct <b>rte_port_out_ops</b> rte_port_sym_crypto_writer_ops [extern]</h3>
<p>Crypto_writer port operations.</p> <h3>struct <b>rte_port_out_ops</b> rte_port_sym_crypto_writer_nodrop_ops [extern]</h3>
<p>Crypto_writer_nodrop port operations.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
