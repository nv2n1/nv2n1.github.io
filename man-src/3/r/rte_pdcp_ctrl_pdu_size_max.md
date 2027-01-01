---
title: "RTE_PDCP_CTRL_PDU_SIZE_MAX(3)"
name: "rte_pdcp_ctrl_pdu_size_max"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_ctrl_pdu_size_max/"
description: "rte_pdcp_hdr.h"
---

<p>rte_pdcp_hdr.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pdcp_cp_data_pdu_sn_12_hdr struct rte_pdcp_up_data_pdu_sn_12_hdr struct rte_pdcp_up_data_pdu_sn_18_hdr struct rte_pdcp_up_ctrl_pdu_hdr</p><h3>Macros</h3><pre><code>#define RTE_PDCP_CTRL_PDU_SIZE_MAX 9000u
#define RTE_PDCP_MAC_I_LEN 4</code></pre><h3>Enumerations</h3><p>enum rte_pdcp_ctrl_pdu_type enum rte_pdcp_pdu_type</p><h2>Detailed Description</h2>
<p>PDCP-related defines</p>

<p>Based on - ETSI TS 138 323 V17.1.0 (2022-08) https://www.etsi.org/deliver/etsi_ts/138300_138399/138323/17.01.00_60/ts_138323v170100p.pdf</p>
<p>Definition in file <b>rte_pdcp_hdr.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PDCP_CTRL_PDU_SIZE_MAX 9000u</h3>
<p>4.3.1</p>

<p>Indicate the maximum supported size of a PDCP Control PDU.</p>
<p>Definition at line <b>24</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>#define RTE_PDCP_MAC_I_LEN 4</h3>
<p>6.3.4 MAC-I</p>

<p>Indicate the size of MAC-I in PDCP PDU.</p>
<p>Definition at line <b>31</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pdcp_ctrl_pdu_type</b></h3>
<p>Indicate type of control information included in the corresponding PDCP Control PDU.</p>
<p>Definition at line <b>37</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h3>enum <b>rte_pdcp_pdu_type</b></h3>
<p>6.3.7 D/C</p>

<p>This field indicates whether the corresponding PDCP PDU is a PDCP Data PDU or a PDCP Control PDU.</p>
<p>Definition at line <b>50</b> of file <b>rte_pdcp_hdr.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
