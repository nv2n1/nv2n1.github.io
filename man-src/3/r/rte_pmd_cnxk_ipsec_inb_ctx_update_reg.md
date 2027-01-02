---
title: "rte_pmd_cnxk_ipsec_inb_ctx_update_reg(3)"
name: "rte_pmd_cnxk_ipsec_inb_ctx_update_reg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_ipsec_inb_ctx_update_reg/"
description: "rte_pmd_cnxk_ipsec_inb_ctx_update_reg"
---

<p>rte_pmd_cnxk_ipsec_inb_ctx_update_reg</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_cnxk.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t ar_base uint64_t ar_valid_mask uint64_t hard_life uint64_t soft_life uint64_t mib_octs uint64_t mib_pkts uint64_t ar_winbits [RTE_PMD_CNXK_AR_WINBITS_SZ]</p><h2>Detailed Description</h2>
<p>Inbound IPsec context update region</p>
<p>Definition at line <b>115</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t ar_base</h3>
<p>Highest sequence number received</p>
<p>Definition at line <b>117</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ar_valid_mask</h3>
<p>Valid bit for 64-bit words of replay window</p>
<p>Definition at line <b>119</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t hard_life</h3>
<p>Hard life for SA</p>
<p>Definition at line <b>121</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t soft_life</h3>
<p>Soft life for SA</p>
<p>Definition at line <b>123</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t mib_octs</h3>
<p>MIB octets</p>
<p>Definition at line <b>125</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t mib_pkts</h3>
<p>MIB packets</p>
<p>Definition at line <b>127</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ar_winbits[<b>RTE_PMD_CNXK_AR_WINBITS_SZ</b>]</h3>
<p>AR window bits</p>
<p>Definition at line <b>129</b> of file <b>rte_pmd_cnxk.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
