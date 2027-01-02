---
title: "rte_security_macsec_sa(3)"
name: "rte_security_macsec_sa"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_macsec_sa/"
description: "rte_security_macsec_sa"
---

<p>rte_security_macsec_sa</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_security_macsec_direction dir struct { const uint8_t * data uint16_t length } key uint8_t salt [RTE_SECURITY_MACSEC_SALT_LEN] uint8_t an: 2 uint32_t ssci uint32_t xpn uint32_t next_pn</p><h2>Detailed Description</h2>
<p>MACsec secure association (SA) configuration structure.</p>
<p>Definition at line <b>352</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_security_macsec_direction</b> dir</h3>
<p>Direction of SA</p>
<p>Definition at line <b>354</b> of file <b>rte_security.h</b>.</p> <h3>const uint8_t* data</h3>
<p>pointer to key data</p>
<p>Definition at line <b>357</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t length</h3>
<p>key length in bytes</p>
<p>Definition at line <b>358</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } key</h3>
<p>MACsec SA key for AES-GCM 128/256</p> <h3>uint8_t salt[<b>RTE_SECURITY_MACSEC_SALT_LEN</b>]</h3>
<p>96-bit value distributed by key agreement protocol</p>
<p>Definition at line <b>361</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t an</h3>
<p>Association number to be used</p>
<p>Definition at line <b>363</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t ssci</h3>
<p>Short Secure Channel Identifier, to be used for XPN cases</p>
<p>Definition at line <b>365</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t xpn</h3>
<p>Extended packet number</p>
<p>Definition at line <b>367</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t next_pn</h3>
<p>Packet number expected/ to be used for next packet of this SA</p>
<p>Definition at line <b>369</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
