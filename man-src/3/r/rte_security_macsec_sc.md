---
title: "rte_security_macsec_sc(3)"
name: "rte_security_macsec_sc"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_macsec_sc/"
description: "rte_security_macsec_sc"
---

<p>rte_security_macsec_sc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_security_macsec_direction dir uint64_t pn_threshold</p><h2>Detailed Description</h2>
<p>MACsec Secure Channel configuration parameters.</p>
<p>Definition at line <b>375</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_security_macsec_direction</b> dir</h3>
<p>Direction of SC</p>
<p>Definition at line <b>377</b> of file <b>rte_security.h</b>.</p> <h3>uint64_t pn_threshold</h3>
<p>Packet number threshold</p>
<p>Definition at line <b>379</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t sa_id</h3>
<p>SAs for each association number</p>

<p>SA ID to be used for encryption</p>
<p>Definition at line <b>383</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t sa_in_use[<b>RTE_SECURITY_MACSEC_NUM_AN</b>]</h3>
<p>flag to denote which all SAs are in use for each association number</p>
<p>Definition at line <b>385</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t active</h3>
<p>Channel is active</p>
<p>Definition at line <b>387</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t is_xpn</h3>
<p>Extended packet number is enabled for SAs</p>
<p>Definition at line <b>389</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t reserved</h3>
<p>Reserved bitfields for future</p>
<p>Definition at line <b>391</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t sa_id_rekey</h3>
<p>Rekeying SA ID to be used for encryption</p>
<p>Definition at line <b>395</b> of file <b>rte_security.h</b>.</p> <h3>uint64_t sci</h3>
<p>SCI value to be used if send_sci is set</p>
<p>Definition at line <b>396</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t re_key_en</h3>
<p>Enable Rekeying</p>
<p>Definition at line <b>398</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
