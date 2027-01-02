---
title: "rte_macsec_sci_hdr(3)"
name: "rte_macsec_sci_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_macsec_sci_hdr/"
description: "rte_macsec_sci_hdr"
---

<p>rte_macsec_sci_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_macsec.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t sci [RTE_MACSEC_SCI_LEN]</p><h2>Detailed Description</h2>
<p>MACsec SCI header (8 bytes) after the MACsec header which is present if SC bit is set in tci_an.</p>
<p>Definition at line <b>51</b> of file <b>rte_macsec.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t sci[<b>RTE_MACSEC_SCI_LEN</b>]</h3>
<p>Optional secure channel ID.</p>
<p>Definition at line <b>52</b> of file <b>rte_macsec.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
