---
title: "rte_pmd_cnxk_crypto_qp_stats(3)"
name: "rte_pmd_cnxk_crypto_qp_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_crypto_qp_stats/"
description: "rte_pmd_cnxk_crypto_qp_stats – Crypto CNXK queue pair stats."
---

<p>rte_pmd_cnxk_crypto_qp_stats – Crypto CNXK queue pair stats.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_cnxk_crypto.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t ctx_enc_pkts uint64_t ctx_enc_bytes uint64_t ctx_dec_pkts uint64_t ctx_dec_bytes</p><h2>Detailed Description</h2>
<p>Crypto CNXK queue pair stats.</p>
<p>This structure represents the queue pair stats retrieved from CPT HW queue.</p>
<p>Definition at line <b>64</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t ctx_enc_pkts</h3>
<p>Packet counter of the packets that used CPT context cache and was encrypted</p>
<p>Definition at line <b>66</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h3>uint64_t ctx_enc_bytes</h3>
<p>Byte counter of the packets that used CPT context cache and was encrypted</p>
<p>Definition at line <b>68</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h3>uint64_t ctx_dec_pkts</h3>
<p>Packet counter of the packets that used CPT context cache and was decrypted</p>
<p>Definition at line <b>70</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h3>uint64_t ctx_dec_bytes</h3>
<p>Byte counter of the packets that used CPT context cache and was decrypted</p>
<p>Definition at line <b>72</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
