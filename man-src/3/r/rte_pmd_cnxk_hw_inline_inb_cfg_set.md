---
title: "rte_pmd_cnxk_hw_inline_inb_cfg_set(3)"
name: "rte_pmd_cnxk_hw_inline_inb_cfg_set"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_hw_inline_inb_cfg_set/"
description: "rte_pmd_cnxk.h"
---

<p>rte_pmd_cnxk.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_compat.h&gt;
#include &lt;rte_ethdev.h&gt;
#include &lt;rte_ether.h&gt;
#include &lt;rte_security.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pmd_cnxk_cpt_q_stats union rte_pmd_cnxk_ipsec_outer_ip_hdr struct rte_pmd_cnxk_ipsec_inb_ctx_update_reg union rte_pmd_cnxk_ipsec_outb_iv struct rte_pmd_cnxk_ipsec_outb_ctx_update_reg struct rte_pmd_cnxk_ipsec_inb_sa struct rte_pmd_cnxk_ipsec_outb_sa union rte_pmd_cnxk_ipsec_hw_sa union rte_pmd_cnxk_cpt_res_s struct rte_pmd_cnxk_cpt_res_s::rte_pmd_cpt_cn10k_res_s struct rte_pmd_cnxk_cpt_res_s::rte_pmd_cpt_cn9k_res_s struct rte_pmd_cnxk_ipsec_inb_cfg</p><h3>Macros</h3><pre><code>#define RTE_PMD_CNXK_AR_WIN_SIZE_MIN 64
#define RTE_PMD_CNXK_AR_WINBITS_SZ (RTE_ALIGN_CEIL(RTE_PMD_CNXK_AR_WIN_SIZE_MAX, 64) / 64)</code></pre><h3>Enumerations</h3><p>enum rte_pmd_cnxk_sec_action_alg { RTE_PMD_CNXK_SEC_ACTION_ALG0, RTE_PMD_CNXK_SEC_ACTION_ALG1, RTE_PMD_CNXK_SEC_ACTION_ALG2, RTE_PMD_CNXK_SEC_ACTION_ALG3, RTE_PMD_CNXK_SEC_ACTION_ALG4 } enum rte_pmd_cnxk_cpt_q_stats_type { RTE_PMD_CNXK_CPT_Q_STATS_INL_DEV, RTE_PMD_CNXK_CPT_Q_STATS_KERNEL, RTE_PMD_CNXK_CPT_Q_STATS_ETHDEV }</p><h3>Functions</h3><pre><code>__rte_experimental int rte_pmd_cnxk_hw_sa_read (uint16_t portid, void *sess, union rte_pmd_cnxk_ipsec_hw_sa *data, uint32_t len, bool inb)
__rte_experimental int rte_pmd_cnxk_hw_sa_write (uint16_t portid, void *sess, union rte_pmd_cnxk_ipsec_hw_sa *data, uint32_t len, bool inb)
__rte_experimental union rte_pmd_cnxk_cpt_res_s * rte_pmd_cnxk_inl_ipsec_res (struct rte_mbuf *mbuf)
__rte_experimental union rte_pmd_cnxk_ipsec_hw_sa * rte_pmd_cnxk_hw_session_base_get (uint16_t portid, bool inb)
__rte_experimental int rte_pmd_cnxk_sa_flush (uint16_t portid, union rte_pmd_cnxk_ipsec_hw_sa *sess, bool inb)
__rte_experimental struct rte_pmd_cnxk_inl_dev_q * rte_pmd_cnxk_inl_dev_qptr_get (void)
__rte_experimental uint16_t rte_pmd_cnxk_inl_dev_submit (struct rte_pmd_cnxk_inl_dev_q *qptr, void *inst, uint16_t nb_inst)
__rte_experimental int rte_pmd_cnxk_cpt_q_stats_get (uint16_t portid, enum rte_pmd_cnxk_cpt_q_stats_type type, struct rte_pmd_cnxk_cpt_q_stats *stats, uint16_t idx)
__rte_experimental void rte_pmd_cnxk_hw_inline_inb_cfg_set (uint16_t portid, struct rte_pmd_cnxk_ipsec_inb_cfg *cfg)
__rte_experimental const char * rte_pmd_cnxk_model_str_get (void)</code></pre><h2>Detailed Description</h2>
<p>CNXK PMD specific functions.</p>
<p>Definition in file <b>rte_pmd_cnxk.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PMD_CNXK_AR_WIN_SIZE_MIN 64</h3>
<p>Anti reply window size supported</p>
<p>Definition at line <b>91</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>#define RTE_PMD_CNXK_AR_WINBITS_SZ (<b>RTE_ALIGN_CEIL</b>(RTE_PMD_CNXK_AR_WIN_SIZE_MAX, 64) / 64)</h3>
<p>u64 array size to fit anti replay window bits</p>
<p>Definition at line <b>96</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pmd_cnxk_sec_action_alg</b></h3>
<p>Algorithm type to be used with security action to calculate SA_index</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PMD_CNXK_SEC_ACTION_ALG0 </i></b></dt> 
<dd>No swizzling of SPI bits into SA index. SA_index is from SA_XOR if enabled.</dd> 
<dt><b><i>RTE_PMD_CNXK_SEC_ACTION_ALG1 </i></b></dt> 
<dd>SPI&lt;31:28&gt; has 4 upper bits which segment the sequence number space. Initial SA_index is from SA_XOR if enabled. SA_alg = { 4'b0, SA_mcam[27:0] + SPI[31:28]}</dd> 
<dt><b><i>RTE_PMD_CNXK_SEC_ACTION_ALG2 </i></b></dt> 
<dd>SPI&lt;27:25&gt; segment the sequence number space. Initial SA_index is from SA_XOR if enabled. SA_alg = { 7'b0, SA_mcam[24:0] + SPI[27:25]}</dd> 
<dt><b><i>RTE_PMD_CNXK_SEC_ACTION_ALG3 </i></b></dt> 
<dd>SPI&lt;28:25&gt; segment the sequence number space. Initial SA_index is from SA_XOR if enabled. SA_alg = { 7'b0, SA_mcam[24:0] + SPI[28:25]}</dd> 
<dt><b><i>RTE_PMD_CNXK_SEC_ACTION_ALG4 </i></b></dt> 
<dd>The inbound SPI maybe &quot;random&quot;, therefore we want the MCAM to be capable of remapping the SPI to an arbitrary SA_index. SPI to SA is done using a lookup in NIX/NPC cam entry with key as SPI, MATCH_ID, LFID.</dd>
</dl>
<p>Definition at line <b>22</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>enum <b>rte_pmd_cnxk_cpt_q_stats_type</b></h3>
<p>CPT queue type for obtaining queue hardware statistics.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_PMD_CNXK_CPT_Q_STATS_INL_DEV </i></b></dt> 
<dd>Type to get Inline Device queue(s) statistics</dd> 
<dt><b><i>RTE_PMD_CNXK_CPT_Q_STATS_KERNEL </i></b></dt> 
<dd>Type to get Inline Inbound queue which is attached to kernel device statistics.</dd> 
<dt><b><i>RTE_PMD_CNXK_CPT_Q_STATS_ETHDEV </i></b></dt> 
<dd>Type to get CPT queue which is attached to ethdev statistics</dd>
</dl>
<p>Definition at line <b>51</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental int rte_pmd_cnxk_hw_sa_read (uint16_t portid, void * sess, union <b>rte_pmd_cnxk_ipsec_hw_sa</b> * data, uint32_t len, bool inb)</h3>
<p>Read HW SA context from session.</p>

<p><b>Parameters</b></p>
<p><i>portid</i> Port identifier of Ethernet device.
<br/>
<i>sess</i> Handle of the security session as void *.
<br/>
<i>data</i> Destination pointer to copy SA context for application.
<br/>
<i>len</i> Length of SA context to copy into data parameter.
<br/>
<i>inb</i> Determines the type of specified SA.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise.</p> <h3>__rte_experimental int rte_pmd_cnxk_hw_sa_write (uint16_t portid, void * sess, union <b>rte_pmd_cnxk_ipsec_hw_sa</b> * data, uint32_t len, bool inb)</h3>
<p>Write HW SA context to session.</p>

<p><b>Parameters</b></p>
<p><i>portid</i> Port identifier of Ethernet device.
<br/>
<i>sess</i> Handle of the security session as void *.
<br/>
<i>data</i> Source data pointer from application to copy SA context into session.
<br/>
<i>len</i> Length of SA context to copy from data parameter.
<br/>
<i>inb</i> Determines the type of specified SA.</p>
<p><b>Returns</b></p>
<p>0 on success, a negative errno value otherwise.</p> <h3>__rte_experimental union <b>rte_pmd_cnxk_cpt_res_s</b> * rte_pmd_cnxk_inl_ipsec_res (struct <b>rte_mbuf</b> * mbuf)</h3>
<p>Get pointer to CPT result info for inline inbound processed pkt.</p>

<p>It is recommended to use this API only when mbuf indicates packet was processed with inline IPsec and there was a failure with the same i.e mbuf-&gt;ol_flags indicates (RTE_MBUF_F_RX_SEC_OFFLOAD | RTE_MBUF_F_RX_SEC_OFFLOAD_FAILED).</p>

<p><b>Parameters</b></p>
<p><i>mbuf</i> Pointer to packet that was just received and was processed with Inline IPsec.</p>
<p><b>Returns</b></p> <ul> <li>Pointer to mbuf location where union <b>rte_pmd_cnxk_cpt_res_s</b><b> is stored on success.</b></li> <li>NULL on failure.</li>
</ul> <h3>__rte_experimental union <b>rte_pmd_cnxk_ipsec_hw_sa</b> * rte_pmd_cnxk_hw_session_base_get (uint16_t portid, bool inb)</h3>
<p>Get pointer to the Inline Inbound or Outbound SA table base.</p>

<p><b>Parameters</b></p>
<p><i>portid</i> Port identifier of Ethernet device.
<br/>
<i>inb</i> Determines the type of SA base to be returned. When inb is true, the method returns the Inbound SA base. When inb is false, the method returns the Outbound SA base.</p>
<p><b>Returns</b></p>
<p>Pointer to Inbound or Outbound SA base.</p> <h3>__rte_experimental int rte_pmd_cnxk_sa_flush (uint16_t portid, union <b>rte_pmd_cnxk_ipsec_hw_sa</b> * sess, bool inb)</h3>
<p>Executes a CPT flush on the specified session.</p>

<p><b>Parameters</b></p>
<p><i>portid</i> Port identifier of Ethernet device.
<br/>
<i>sess</i> Handle of the session on which the CPT flush will be executed.
<br/>
<i>inb</i> Determines the type of SA to be flushed, Inbound or Outbound.</p>
<p><b>Returns</b></p>
<p>0 Upon success, a negative errno value otherwise.</p> <h3>__rte_experimental struct rte_pmd_cnxk_inl_dev_q * rte_pmd_cnxk_inl_dev_qptr_get (void )</h3>
<p>Get queue pointer of Inline Device.</p>

<p><b>Returns</b></p> <ul> <li>Pointer to queue structure that would be the input to submit API.</li> <li>NULL upon failure.</li>
</ul> <h3>__rte_experimental uint16_t rte_pmd_cnxk_inl_dev_submit (struct rte_pmd_cnxk_inl_dev_q * qptr, void * inst, uint16_t nb_inst)</h3>
<p>Submit CPT instruction(s) (cpt_inst_s) to Inline Device.</p>

<p><b>Parameters</b></p>
<p><i>qptr</i> Pointer obtained with <b>rte_pmd_cnxk_inl_dev_qptr_get</b><b>.</b>
<br/>
<i>inst</i> Pointer to an array of cpt_inst_s prapared by application.
<br/>
<i>nb_inst</i> Number of instructions to be processed.</p>
<p><b>Returns</b></p>
<p>Number of instructions processed.</p> <h3>__rte_experimental int rte_pmd_cnxk_cpt_q_stats_get (uint16_t portid, enum <b>rte_pmd_cnxk_cpt_q_stats_type</b> type, struct <b>rte_pmd_cnxk_cpt_q_stats</b> * stats, uint16_t idx)</h3>
<p>Retrieves the hardware statistics of a given port and stats type.</p>

<p><b>Parameters</b></p>
<p><i>portid</i> Port identifier of Ethernet device.
<br/>
<i>type</i> The type of hardware statistics to retrieve, as defined in the enum <b>rte_pmd_cnxk_cpt_q_stats_type</b><b>.</b>
<br/>
<i>stats</i> Pointer where the retrieved statistics will be stored.
<br/>
<i>idx</i> The index of the queue of a given type.</p>
<p><b>Returns</b></p>
<p>0 Upon success, a negative errno value otherwise.</p> <h3>__rte_experimental void rte_pmd_cnxk_hw_inline_inb_cfg_set (uint16_t portid, struct <b>rte_pmd_cnxk_ipsec_inb_cfg</b> * cfg)</h3>
<p>Set the configuration for hardware inline inbound IPsec processing. This API must be called before calling the <b>rte_eth_dev_configure</b><b> API.</b></p>

<p><b>Parameters</b></p>
<p><i>portid</i> Port identifier of Ethernet device.
<br/>
<i>cfg</i> Pointer to the IPsec inbound configuration structure.</p> <h3>__rte_experimental const char * rte_pmd_cnxk_model_str_get (void )</h3>
<p>Retrieves model name on which it is running as a string.</p>

<p><b>Returns</b></p>
<p>Returns model string, ex.&quot;cn10ka_a1&quot;</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
