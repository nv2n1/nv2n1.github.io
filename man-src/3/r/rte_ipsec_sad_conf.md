---
title: "rte_ipsec_sad_conf(3)"
name: "rte_ipsec_sad_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_sad_conf/"
description: "rte_ipsec_sad_conf"
---

<p>rte_ipsec_sad_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ipsec_sad.h&gt;</code></pre><h3>Data Fields</h3><p>int socket_id uint32_t max_sa [RTE_IPSEC_SAD_KEY_TYPE_MASK] uint32_t flags</p><h2>Detailed Description</h2>
<p>IPsec SAD configuration structure</p>
<p>Definition at line <b>58</b> of file <b>rte_ipsec_sad.h</b>.</p> <h2>Field Documentation</h2> <h3>int socket_id</h3>
<p>CPU socket ID where rte_ipsec_sad should be allocated</p>
<p>Definition at line <b>60</b> of file <b>rte_ipsec_sad.h</b>.</p> <h3>uint32_t max_sa[RTE_IPSEC_SAD_KEY_TYPE_MASK]</h3>
<p>maximum number of SA for each type of key</p>
<p>Definition at line <b>62</b> of file <b>rte_ipsec_sad.h</b>.</p> <h3>uint32_t flags</h3>
<p>RTE_IPSEC_SAD_FLAG_* flags</p>
<p>Definition at line <b>64</b> of file <b>rte_ipsec_sad.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
