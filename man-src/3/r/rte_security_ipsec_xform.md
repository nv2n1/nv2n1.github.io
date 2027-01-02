---
title: "rte_security_ipsec_xform(3)"
name: "rte_security_ipsec_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_ipsec_xform/"
description: "rte_security_ipsec_xform"
---

<p>rte_security_ipsec_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t spi uint32_t salt struct rte_security_ipsec_sa_options options enum rte_security_ipsec_sa_direction direction enum rte_security_ipsec_sa_protocol proto enum rte_security_ipsec_sa_mode mode struct rte_security_ipsec_tunnel_param tunnel struct rte_security_ipsec_lifetime life uint32_t replay_win_sz union { } esn struct rte_security_ipsec_udp_param udp</p><h2>Detailed Description</h2>
<p>IPsec security association configuration data.</p>

<p>This structure contains data required to create an IPsec SA security session.</p>
<p>Definition at line <b>301</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t spi</h3>
<p>SA security parameter index</p>
<p>Definition at line <b>302</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t salt</h3>
<p>SA salt</p>
<p>Definition at line <b>304</b> of file <b>rte_security.h</b>.</p> <h3>struct <b>rte_security_ipsec_sa_options</b> options</h3>
<p>various SA options</p>
<p>Definition at line <b>306</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_sa_direction</b> direction</h3>
<p>IPSec SA Direction - Egress/Ingress</p>
<p>Definition at line <b>308</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_sa_protocol</b> proto</h3>
<p>IPsec SA Protocol - AH/ESP</p>
<p>Definition at line <b>310</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_sa_mode</b> mode</h3>
<p>IPsec SA Mode - transport/tunnel</p>
<p>Definition at line <b>312</b> of file <b>rte_security.h</b>.</p> <h3>struct <b>rte_security_ipsec_tunnel_param</b> tunnel</h3>
<p>Tunnel parameters, NULL for transport mode</p>
<p>Definition at line <b>314</b> of file <b>rte_security.h</b>.</p> <h3>struct <b>rte_security_ipsec_lifetime</b> life</h3>
<p>IPsec SA lifetime</p>
<p>Definition at line <b>316</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t replay_win_sz</h3>
<p>Anti replay window size to enable sequence replay attack handling. replay checking is disabled if the window size is 0.</p>
<p>Definition at line <b>318</b> of file <b>rte_security.h</b>.</p> <h3>union { ... } esn</h3>
<p>Extended Sequence Number</p> <h3>struct rte_security_ipsec_udp_param udp</h3>
<p>UDP parameters, ignored when udp_encap option not specified</p>
<p>Definition at line <b>330</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
