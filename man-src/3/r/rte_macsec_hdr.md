---
title: "rte_macsec_hdr(3)"
name: "rte_macsec_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_macsec_hdr/"
description: "rte_macsec_hdr"
---

<p>rte_macsec_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_macsec.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t tci_an uint8_t short_length:6 rte_be32_t packet_number</p><h2>Detailed Description</h2>
<p>MACsec Header (SecTAG)</p>
<p>Definition at line <b>28</b> of file <b>rte_macsec.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t tci_an</h3>
<p>Tag control information and Association number of secure channel. Various bits of TCI and AN are masked using RTE_MACSEC_TCI_* and RTE_MACSEC_AN_MASK.</p>
<p>Definition at line <b>33</b> of file <b>rte_macsec.h</b>.</p> <h3>uint8_t short_length</h3>
<p>Short Length.</p>
<p>Definition at line <b>35</b> of file <b>rte_macsec.h</b>.</p> <h3><b>rte_be32_t</b> packet_number</h3>
<p>Packet number to support replay protection.</p>
<p>Definition at line <b>41</b> of file <b>rte_macsec.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
