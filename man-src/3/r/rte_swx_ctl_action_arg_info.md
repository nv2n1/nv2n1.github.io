---
title: "rte_swx_ctl_action_arg_info(3)"
name: "rte_swx_ctl_action_arg_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ctl_action_arg_info/"
description: "rte_swx_ctl_action_arg_info"
---

<p>rte_swx_ctl_action_arg_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ctl.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_SWX_CTL_NAME_SIZE] uint32_t n_bits int is_network_byte_order</p><h2>Detailed Description</h2>
<p>Action argument info.</p>
<p>Definition at line <b>182</b> of file <b>rte_swx_ctl.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_SWX_CTL_NAME_SIZE</b>]</h3>
<p>Action argument name.</p>
<p>Definition at line <b>184</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_bits</h3>
<p>Action argument size (in bits).</p>
<p>Definition at line <b>187</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>int is_network_byte_order</h3>
<p>Non-zero (true) when this action argument must be stored in the table in network byte order (NBO), zero when it must be stored in host byte order (HBO).</p>
<p>Definition at line <b>193</b> of file <b>rte_swx_ctl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
