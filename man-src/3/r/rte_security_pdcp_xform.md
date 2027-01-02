---
title: "rte_security_pdcp_xform(3)"
name: "rte_security_pdcp_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_pdcp_xform/"
description: "rte_security_pdcp_xform"
---

<p>rte_security_pdcp_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>int8_t bearer uint8_t en_ordering uint8_t remove_duplicates enum rte_security_pdcp_domain domain enum rte_security_pdcp_direction pkt_dir enum rte_security_pdcp_sn_size sn_size uint32_t hfn uint32_t hfn_threshold uint8_t hfn_ovrd uint8_t sdap_enabled uint16_t reserved</p><h2>Detailed Description</h2>
<p>PDCP security association configuration data.</p>

<p>This structure contains data required to create a PDCP security session.</p>
<p>Definition at line <b>536</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>int8_t bearer</h3>
<p>PDCP bearer ID</p>
<p>Definition at line <b>537</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t en_ordering</h3>
<p>Enable in order delivery, this field shall be set only if driver/HW is capable. See RTE_SECURITY_PDCP_ORDERING_CAP.</p>
<p>Definition at line <b>541</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t remove_duplicates</h3>
<p>Notify driver/HW to detect and remove duplicate packets. This field should be set only when driver/hw is capable. See RTE_SECURITY_PDCP_DUP_DETECT_CAP.</p>
<p>Definition at line <b>546</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_pdcp_domain</b> domain</h3>
<p>PDCP mode of operation: Control or data</p>
<p>Definition at line <b>548</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_pdcp_direction</b> pkt_dir</h3>
<p>PDCP Frame Direction 0:UL 1:DL</p>
<p>Definition at line <b>550</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_pdcp_sn_size</b> sn_size</h3>
<p>Sequence number size, 5/7/12/15/18</p>
<p>Definition at line <b>552</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t hfn</h3>
<p>Starting Hyper Frame Number to be used together with the SN from the PDCP frames</p>
<p>Definition at line <b>556</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t hfn_threshold</h3>
<p>HFN Threshold for key renegotiation</p>
<p>Definition at line <b>558</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t hfn_ovrd</h3>
<p>HFN can be given as a per packet value also. As we do not have IV in case of PDCP, and HFN is used to generate IV. IV field can be used to get the per packet HFN while enq/deq. If hfn_ovrd field is set, user is expected to set the per packet HFN in place of IV. PMDs will extract the HFN and perform operations accordingly.</p>
<p>Definition at line <b>567</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t sdap_enabled</h3>
<p>In case of 5G NR, a new protocol (SDAP) header may be set inside PDCP payload which should be authenticated but not encrypted. Hence, driver should be notified if SDAP is enabled or not, so that SDAP header is not encrypted.</p>
<p>Definition at line <b>573</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t reserved</h3>
<p>Reserved for future</p>
<p>Definition at line <b>575</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
