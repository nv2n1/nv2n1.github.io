---
title: "rte_swx_ipsec_sa_authentication_params(3)"
name: "rte_swx_ipsec_sa_authentication_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ipsec_sa_authentication_params/"
description: "rte_swx_ipsec_sa_authentication_params"
---

<p>rte_swx_ipsec_sa_authentication_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ipsec.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_crypto_auth_algorithm alg uint8_t key [RTE_SWX_IPSEC_KEY_SIZE_MAX] uint32_t key_size</p><h2>Detailed Description</h2>
<p>IPsec SA crypto authentication parameters.</p>
<p>Definition at line <b>201</b> of file <b>rte_swx_ipsec.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_auth_algorithm</b> alg</h3>
<p>Authentication algorithm.</p>
<p>Definition at line <b>203</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>uint8_t key[<b>RTE_SWX_IPSEC_KEY_SIZE_MAX</b>]</h3>
<p>Authentication key.</p>
<p>Definition at line <b>206</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>uint32_t key_size</h3>
<p>Authentication key size in bytes.</p>
<p>Definition at line <b>209</b> of file <b>rte_swx_ipsec.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
