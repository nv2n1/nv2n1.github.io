---
title: "rte_swx_ipsec_sa_params(3)"
name: "rte_swx_ipsec_sa_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ipsec_sa_params/"
description: "rte_swx_ipsec_sa_params"
---

<p>rte_swx_ipsec_sa_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ipsec.h&gt;</code></pre><h3>Data Fields</h3><p>int encrypt struct { int is_aead } crypto struct rte_swx_ipsec_sa_encap_params encap</p><h2>Detailed Description</h2>
<p>IPsec Security Association (SA) parameters.</p>
<p>Definition at line <b>261</b> of file <b>rte_swx_ipsec.h</b>.</p> <h2>Field Documentation</h2> <h3>int encrypt</h3>
<p>Crypto operation: encrypt when non-zero, decrypt when zero.</p>
<p>Definition at line <b>263</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct <b>rte_swx_ipsec_sa_cipher_params</b> cipher</h3>
<p>Crypto cipher operation parameters.</p>
<p>Definition at line <b>270</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct <b>rte_swx_ipsec_sa_authentication_params</b> auth</h3>
<p>Crypto authentication operation parameters.</p>
<p>Definition at line <b>273</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct <b>rte_swx_ipsec_sa_aead_params</b> aead</h3>
<p>Crypto AEAD operation parameters.</p>
<p>Definition at line <b>277</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>int is_aead</h3>
<p>Non-zero for AEAD, zero for cipher &amp; authentication.</p>
<p>Definition at line <b>281</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct { ... } crypto</h3>
<p>Crypto operation parameters.</p> <h3>struct <b>rte_swx_ipsec_sa_encap_params</b> encap</h3>
<p>Packet encasulation parameters.</p>
<p>Definition at line <b>285</b> of file <b>rte_swx_ipsec.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
