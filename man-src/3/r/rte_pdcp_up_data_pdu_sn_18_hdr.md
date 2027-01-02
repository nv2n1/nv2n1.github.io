---
title: "rte_pdcp_up_data_pdu_sn_18_hdr(3)"
name: "rte_pdcp_up_data_pdu_sn_18_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_up_data_pdu_sn_18_hdr/"
description: "rte_pdcp_up_data_pdu_sn_18_hdr"
---

<p>rte_pdcp_up_data_pdu_sn_18_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pdcp_hdr.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t sn_17_16: 2 uint8_t r: 5 uint8_t d_c: 1 uint8_t sn_15_8 uint8_t sn_7_0</p><h2>Detailed Description</h2>
<p>6.2.2.3 Data PDU for DRBs and MRBs with 18 bits PDCP SN</p>
<p>Definition at line <b>91</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t sn_17_16</h3>
<p>Sequence number bits 16-17</p>
<p>Definition at line <b>93</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>uint8_t r</h3>
<p>Reserved</p>
<p>Definition at line <b>94</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>uint8_t d_c</h3>
<p>D/C bit</p>
<p>Definition at line <b>95</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>uint8_t sn_15_8</h3>
<p>Sequence number bits 8-15</p>
<p>Definition at line <b>101</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>uint8_t sn_7_0</h3>
<p>Sequence number bits 0-7</p>
<p>Definition at line <b>102</b> of file <b>rte_pdcp_hdr.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
