---
title: "rte_pdcp_entity_conf(3)"
name: "rte_pdcp_entity_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_entity_conf/"
description: "rte_pdcp_entity_conf"
---

<p>rte_pdcp_entity_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pdcp.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_security_pdcp_xform pdcp_xfrm struct rte_crypto_sym_xform * crypto_xfrm struct rte_mempool * sess_mpool struct rte_mempool * cop_pool struct rte_mempool * ctrl_pdu_pool uint32_t sn bool is_slrb bool en_sec_offload uint8_t dev_id bool reverse_iv_direction bool status_report_required bool out_of_order_delivery struct rte_pdcp_t_reordering t_reordering</p><h2>Detailed Description</h2>
<p>PDCP entity configuration to be used for establishing an entity.</p>
<p>Definition at line <b>118</b> of file <b>rte_pdcp.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_security_pdcp_xform</b> pdcp_xfrm</h3>
<p>PDCP transform for the entity.</p>
<p>Definition at line <b>120</b> of file <b>rte_pdcp.h</b>.</p> <h3>struct <b>rte_crypto_sym_xform</b>* crypto_xfrm</h3>
<p>Crypto transform applicable for the entity.</p>
<p>Definition at line <b>122</b> of file <b>rte_pdcp.h</b>.</p> <h3>struct <b>rte_mempool</b>* sess_mpool</h3>
<p>Mempool for crypto symmetric session.</p>
<p>Definition at line <b>124</b> of file <b>rte_pdcp.h</b>.</p> <h3>struct <b>rte_mempool</b>* cop_pool</h3>
<p>Crypto op pool.</p>
<p>Definition at line <b>126</b> of file <b>rte_pdcp.h</b>.</p> <h3>struct <b>rte_mempool</b>* ctrl_pdu_pool</h3>
<p>Mbuf pool to be used for allocating control PDUs.</p>
<p>Definition at line <b>128</b> of file <b>rte_pdcp.h</b>.</p> <h3>uint32_t sn</h3>
<p>Sequence number value to be used. 32 bit count value to be used for the first packet would be derived based on HFN (<b>rte_security_pdcp_xform.hfn</b><b>) and SN.</b></p>
<p>Definition at line <b>134</b> of file <b>rte_pdcp.h</b>.</p> <h3>bool is_slrb</h3>
<p>Indicate whether the PDCP entity belongs to Side Link Radio Bearer.</p>
<p>Definition at line <b>136</b> of file <b>rte_pdcp.h</b>.</p> <h3>bool en_sec_offload</h3>
<p>Enable security offload on the device specified.</p>
<p>Definition at line <b>138</b> of file <b>rte_pdcp.h</b>.</p> <h3>uint8_t dev_id</h3>
<p>Device on which security/crypto session need to be created.</p>
<p>Definition at line <b>140</b> of file <b>rte_pdcp.h</b>.</p> <h3>bool reverse_iv_direction</h3>
<p>Reverse direction during IV generation. Can be used to simulate UE crypto processing.</p>
<p>Definition at line <b>145</b> of file <b>rte_pdcp.h</b>.</p> <h3>bool status_report_required</h3>
<p>Status report required (specified in TS 38.331).</p>

<p>If PDCP entity is configured to send a PDCP status report, the upper layer application may request a receiving PDCP entity to generate a PDCP status report using <b>rte_pdcp_control_pdu_create</b><b>. In addition, PDCP status reports may be generated during operations such as entity re-establishment.</b></p>
<p>Definition at line <b>155</b> of file <b>rte_pdcp.h</b>.</p> <h3>bool out_of_order_delivery</h3>
<p>Enable out of order delivery.</p>
<p>Definition at line <b>157</b> of file <b>rte_pdcp.h</b>.</p> <h3>struct <b>rte_pdcp_t_reordering</b> t_reordering</h3>
<p>t-Reordering timer configuration.</p>
<p>Definition at line <b>159</b> of file <b>rte_pdcp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
