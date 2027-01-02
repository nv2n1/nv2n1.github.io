---
title: "rte_l2tpv2_msg_without_ns_nr(3)"
name: "rte_l2tpv2_msg_without_ns_nr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_l2tpv2_msg_without_ns_nr/"
description: "rte_l2tpv2_msg_without_ns_nr"
---

<p>rte_l2tpv2_msg_without_ns_nr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_l2tpv2.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t length rte_be16_t tunnel_id rte_be16_t session_id rte_be16_t offset_size uint8_t * offset_padding</p><h2>Detailed Description</h2>
<p>L2TPv2 message Header contains all options except ns_nr(length, offset size, offset padding). Ns and Nr MUST be together.</p>
<p>Definition at line <b>156</b> of file <b>rte_l2tpv2.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> length</h3>
<p><b>length(16)</b></p>
<p>Definition at line <b>157</b> of file <b>rte_l2tpv2.h</b>.</p> <h3><b>rte_be16_t</b> tunnel_id</h3>
<p>tunnel ID(16)</p>
<p>Definition at line <b>158</b> of file <b>rte_l2tpv2.h</b>.</p> <h3><b>rte_be16_t</b> session_id</h3>
<p>session ID(16)</p>
<p>Definition at line <b>159</b> of file <b>rte_l2tpv2.h</b>.</p> <h3><b>rte_be16_t</b> offset_size</h3>
<p>offset size(16)</p>
<p>Definition at line <b>160</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>uint8_t* offset_padding</h3>
<p>offset padding(variable length)</p>
<p>Definition at line <b>161</b> of file <b>rte_l2tpv2.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
