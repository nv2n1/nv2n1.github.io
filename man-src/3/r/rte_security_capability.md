---
title: "rte_security_capability(3)"
name: "rte_security_capability"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_capability/"
description: "rte_security_capability"
---

<p>rte_security_capability</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_security_session_action_type action enum rte_security_session_protocol protocol const struct rte_cryptodev_capabilities * crypto_capabilities uint32_t ol_flags</p><h2>Detailed Description</h2>
<p>Security capability definition</p>
<p>Definition at line <b>1247</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_security_session_action_type</b> action</h3>
<p>Security action type</p>
<p>Definition at line <b>1248</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_session_protocol</b> protocol</h3>
<p>Security protocol</p>
<p>Definition at line <b>1250</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_sa_protocol</b> proto</h3>
<p>IPsec SA protocol</p>
<p>Definition at line <b>1254</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_sa_mode</b> mode</h3>
<p>IPsec SA mode</p>
<p>Definition at line <b>1256</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_ipsec_sa_direction</b> direction</h3>
<p>IPsec SA direction</p>
<p>Definition at line <b>1258</b> of file <b>rte_security.h</b>.</p> <h3>struct <b>rte_security_ipsec_sa_options</b> options</h3>
<p>IPsec SA supported options</p>
<p>Definition at line <b>1260</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t replay_win_sz_max</h3>
<p>IPsec Anti Replay Window Size. A '0' value indicates that Anti Replay is not supported.</p>
<p>Definition at line <b>1262</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } ipsec</h3>
<p>IPsec capability</p> <h3>uint16_t mtu</h3>
<p>MTU supported for inline TX</p>
<p>Definition at line <b>1270</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_macsec_alg</b> alg</h3>
<p>MACsec algorithm to be used</p>
<p>Definition at line <b>1272</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t max_nb_sc</h3>
<p>Maximum number of secure channels supported</p>
<p>Definition at line <b>1274</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t max_nb_sa</h3>
<p>Maximum number of SAs supported</p>
<p>Definition at line <b>1276</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t max_nb_sess</h3>
<p>Maximum number of SAs supported</p>
<p>Definition at line <b>1278</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t replay_win_sz</h3>
<p>MACsec anti replay window size</p>
<p>Definition at line <b>1280</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t relative_sectag_insert</h3>
<p>Support Sectag insertion at relative offset</p>
<p>Definition at line <b>1282</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t fixed_sectag_insert</h3>
<p>Support Sectag insertion at fixed offset</p>
<p>Definition at line <b>1284</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t icv_include_da_sa</h3>
<p>ICV includes source and destination MAC addresses</p>
<p>Definition at line <b>1286</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t ctrl_port_enable</h3>
<p>Control port traffic is supported</p>
<p>Definition at line <b>1288</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t preserve_sectag</h3>
<p>Do not strip SecTAG after processing</p>
<p>Definition at line <b>1290</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t preserve_icv</h3>
<p>Do not strip ICV from the packet after processing</p>
<p>Definition at line <b>1292</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t validate_frames</h3>
<p>Support frame validation as per RTE_SECURITY_MACSEC_VALIDATE_*</p>
<p>Definition at line <b>1294</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t re_key</h3>
<p>support re-keying on SA expiry</p>
<p>Definition at line <b>1296</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t anti_replay</h3>
<p>support anti replay</p>
<p>Definition at line <b>1298</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t reserved</h3>
<p>Reserved bitfields for future capabilities</p>
<p>Definition at line <b>1300</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } macsec</h3>
<p>MACsec capability</p> <h3>enum <b>rte_security_pdcp_domain</b> domain</h3>
<p>PDCP mode of operation: Control or data</p>
<p>Definition at line <b>1304</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t capa_flags</h3>
<p>Capability flags, see RTE_SECURITY_PDCP_*</p>
<p>Definition at line <b>1306</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } pdcp</h3>
<p>PDCP capability</p> <h3>enum <b>rte_security_docsis_direction</b> direction</h3>
<p>DOCSIS direction</p>
<p>Definition at line <b>1311</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } docsis</h3>
<p>DOCSIS capability</p> <h3>enum <b>rte_security_tls_version</b> ver</h3>
<p>TLS record version.</p>
<p>Definition at line <b>1316</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_tls_sess_type</b> type</h3>
<p>TLS record session type.</p>
<p>Definition at line <b>1318</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t ar_win_size</h3>
<p>Maximum anti replay window size supported for DTLS 1.2 record read operation. Value of 0 means anti replay check is not supported.</p>
<p>Definition at line <b>1320</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } tls_record</h3>
<p>TLS record capability</p> <h3>const struct <b>rte_cryptodev_capabilities</b>* crypto_capabilities</h3>
<p>Corresponding crypto capabilities for security capability</p>
<p>Definition at line <b>1328</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t ol_flags</h3>
<p>Device offload flags</p>
<p>Definition at line <b>1331</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
