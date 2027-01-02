---
title: "rte_pmd_cnxk_ipsec_outer_ip_hdr(3)"
name: "rte_pmd_cnxk_ipsec_outer_ip_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_ipsec_outer_ip_hdr/"
description: "rte_pmd_cnxk_ipsec_outer_ip_hdr"
---

<p>rte_pmd_cnxk_ipsec_outer_ip_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_cnxk.h&gt;</code></pre><h2>Detailed Description</h2>
<p>Outer header info for Inbound or Outbound</p>
<p>Definition at line <b>99</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t dst_addr</h3>
<p>IPv4 destination</p>
<p>Definition at line <b>102</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint32_t src_addr</h3>
<p>IPv4 source</p>
<p>Definition at line <b>104</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint8_t src_addr[16]</h3>
<p>IPv6 source</p>
<p>Definition at line <b>108</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint8_t dst_addr[16]</h3>
<p>IPv6 destination</p>
<p>Definition at line <b>110</b> of file <b>rte_pmd_cnxk.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
