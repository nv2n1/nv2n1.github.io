---
title: "rte_security_ops(3)"
name: "rte_security_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_ops/"
description: "rte_security_ops"
---

<p>rte_security_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security_driver.h&gt;</code></pre><h3>Data Fields</h3><p>security_session_create_t session_create security_session_update_t session_update security_session_get_size session_get_size security_session_stats_get_t session_stats_get security_session_destroy_t session_destroy security_set_pkt_metadata_t set_pkt_metadata security_capabilities_get_t capabilities_get security_macsec_sc_create_t macsec_sc_create security_macsec_sc_destroy_t macsec_sc_destroy security_macsec_sa_create_t macsec_sa_create security_macsec_sa_destroy_t macsec_sa_destroy security_macsec_sc_stats_get_t macsec_sc_stats_get security_macsec_sa_stats_get_t macsec_sa_stats_get security_rx_inject_configure rx_inject_configure security_inb_pkt_rx_inject inb_pkt_rx_inject</p><h2>Detailed Description</h2>
<p>Security operations function pointer table</p>
<p>Definition at line <b>300</b> of file <b>rte_security_driver.h</b>.</p> <h2>Field Documentation</h2> <h3><b>security_session_create_t</b> session_create</h3>
<p>Configure a security session.</p>
<p>Definition at line <b>301</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_session_update_t</b> session_update</h3>
<p>Update a security session.</p>
<p>Definition at line <b>303</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_session_get_size</b> session_get_size</h3>
<p>Return size of security session.</p>
<p>Definition at line <b>305</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_session_stats_get_t</b> session_stats_get</h3>
<p>Get security session statistics.</p>
<p>Definition at line <b>307</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_session_destroy_t</b> session_destroy</h3>
<p>Clear a security sessions private data.</p>
<p>Definition at line <b>309</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_set_pkt_metadata_t</b> set_pkt_metadata</h3>
<p>Update mbuf metadata.</p>
<p>Definition at line <b>311</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_capabilities_get_t</b> capabilities_get</h3>
<p>Get security capabilities.</p>
<p>Definition at line <b>313</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_macsec_sc_create_t</b> macsec_sc_create</h3>
<p>Configure a MACsec security channel (SC).</p>
<p>Definition at line <b>315</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_macsec_sc_destroy_t</b> macsec_sc_destroy</h3>
<p>Free a MACsec security channel (SC).</p>
<p>Definition at line <b>317</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_macsec_sa_create_t</b> macsec_sa_create</h3>
<p>Configure a MACsec security association (SA).</p>
<p>Definition at line <b>319</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_macsec_sa_destroy_t</b> macsec_sa_destroy</h3>
<p>Free a MACsec security association (SA).</p>
<p>Definition at line <b>321</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_macsec_sc_stats_get_t</b> macsec_sc_stats_get</h3>
<p>Get MACsec SC statistics.</p>
<p>Definition at line <b>323</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_macsec_sa_stats_get_t</b> macsec_sa_stats_get</h3>
<p>Get MACsec SA statistics.</p>
<p>Definition at line <b>325</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_rx_inject_configure</b> rx_inject_configure</h3>
<p>Rx inject configure.</p>
<p>Definition at line <b>327</b> of file <b>rte_security_driver.h</b>.</p> <h3><b>security_inb_pkt_rx_inject</b> inb_pkt_rx_inject</h3>
<p>Perform security processing and do Rx inject.</p>
<p>Definition at line <b>329</b> of file <b>rte_security_driver.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
