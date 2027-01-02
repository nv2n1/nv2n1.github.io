---
title: "rte_l2tpv2_msg_without_offset(3)"
name: "rte_l2tpv2_msg_without_offset"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_l2tpv2_msg_without_offset/"
description: "rte_l2tpv2_msg_without_offset"
---

<p>rte_l2tpv2_msg_without_offset</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_l2tpv2.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t length rte_be16_t tunnel_id rte_be16_t session_id rte_be16_t ns rte_be16_t nr</p><h2>Detailed Description</h2>
<p>L2TPv2 message Header contains all options except ns_nr(length, ns, nr). offset size and offset padding MUST be together.</p>
<p>Definition at line <b>168</b> of file <b>rte_l2tpv2.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> length</h3>
<p><b>length(16)</b></p>
<p>Definition at line <b>169</b> of file <b>rte_l2tpv2.h</b>.</p> <h3><b>rte_be16_t</b> tunnel_id</h3>
<p>tunnel ID(16)</p>
<p>Definition at line <b>170</b> of file <b>rte_l2tpv2.h</b>.</p> <h3><b>rte_be16_t</b> session_id</h3>
<p>session ID(16)</p>
<p>Definition at line <b>171</b> of file <b>rte_l2tpv2.h</b>.</p> <h3><b>rte_be16_t</b> ns</h3>
<p>Ns(16)</p>
<p>Definition at line <b>172</b> of file <b>rte_l2tpv2.h</b>.</p> <h3><b>rte_be16_t</b> nr</h3>
<p>Nr(16)</p>
<p>Definition at line <b>173</b> of file <b>rte_l2tpv2.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
