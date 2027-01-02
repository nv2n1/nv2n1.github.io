---
title: "rte_table_action_sym_crypto_params(3)"
name: "rte_table_action_sym_crypto_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_sym_crypto_params/"
description: "rte_table_action_sym_crypto_params"
---

<p>rte_table_action_sym_crypto_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_crypto_sym_xform * xform uint32_t data_offset</p><h2>Detailed Description</h2>
<p>Symmetric Crypto action parameters (per table rule).</p>
<p>Definition at line <b>747</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_crypto_sym_xform</b>* xform</h3>
<p>Xform pointer contains all relevant information</p>
<p>Definition at line <b>750</b> of file <b>rte_table_action.h</b>.</p> <h3>uint32_t data_offset</h3>
<p>Offset within the input packet buffer to the first byte of data to be processed by the crypto unit. Offset 0 points to the first byte of the MBUF structure.</p>
<p>Definition at line <b>757</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlo</b> cipher_iv</h3>
<p>Cipher iv data.</p>
<p>Definition at line <b>762</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlo</b> cipher_iv_update</h3>
<p>Cipher iv data.</p>
<p>Definition at line <b>765</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlo</b> auth_iv</h3>
<p>Auth iv data.</p>
<p>Definition at line <b>768</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlo</b> auth_iv_update</h3>
<p>Auth iv data.</p>
<p>Definition at line <b>771</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlo</b> aad</h3>
<p>AEAD AAD data.</p>
<p>Definition at line <b>777</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlo</b> iv</h3>
<p>AEAD iv data.</p>
<p>Definition at line <b>780</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlo</b> aad_update</h3>
<p>AEAD AAD data.</p>
<p>Definition at line <b>783</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_table_action_vlo</b> iv_update</h3>
<p>AEAD iv data.</p>
<p>Definition at line <b>786</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
