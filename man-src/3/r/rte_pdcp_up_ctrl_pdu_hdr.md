---
title: "rte_pdcp_up_ctrl_pdu_hdr(3)"
name: "rte_pdcp_up_ctrl_pdu_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_up_ctrl_pdu_hdr/"
description: "rte_pdcp_up_ctrl_pdu_hdr"
---

<p>rte_pdcp_up_ctrl_pdu_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pdcp_hdr.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t r: 4 uint8_t pdu_type: 3 uint8_t d_c: 1 rte_be32_t fmc uint8_t bitmap []</p><h2>Detailed Description</h2>
<p>6.2.3.1 Control PDU for PDCP status report</p>
<p>Definition at line <b>109</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t r</h3>
<p>Reserved</p>
<p>Definition at line <b>111</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>uint8_t pdu_type</h3>
<p>Control PDU type</p>
<p>Definition at line <b>112</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>uint8_t d_c</h3>
<p>D/C bit</p>
<p>Definition at line <b>113</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3><b>rte_be32_t</b> fmc</h3>
<p>6.3.9 FMC</p>

<p>First Missing COUNT. This field indicates the COUNT value of the first missing PDCP SDU within the reordering window, i.e. RX_DELIV.</p>
<p>Definition at line <b>125</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>uint8_t bitmap[]</h3>
<p>6.3.10 Bitmap</p>

<p>Length: Variable. The length of the bitmap field can be 0.</p>

<p>This field indicates which SDUs are missing and which SDUs are correctly received in the receiving PDCP entity. The bit position of Nth bit in the Bitmap is N, i.e., the bit position of the first bit in the Bitmap is 1.</p>
<p>Definition at line <b>136</b> of file <b>rte_pdcp_hdr.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
