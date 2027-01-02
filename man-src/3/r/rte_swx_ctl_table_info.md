---
title: "rte_swx_ctl_table_info(3)"
name: "rte_swx_ctl_table_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ctl_table_info/"
description: "rte_swx_ctl_table_info"
---

<p>rte_swx_ctl_table_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ctl.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_SWX_CTL_NAME_SIZE] char args [RTE_SWX_CTL_NAME_SIZE] uint32_t n_match_fields uint32_t n_actions int default_action_is_const rte_swx_hash_func_t hash_func uint32_t size</p><h2>Detailed Description</h2>
<p>Table info.</p>
<p>Definition at line <b>223</b> of file <b>rte_swx_ctl.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_SWX_CTL_NAME_SIZE</b>]</h3>
<p>Table name.</p>
<p>Definition at line <b>225</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>char args[<b>RTE_SWX_CTL_NAME_SIZE</b>]</h3>
<p>Table creation arguments.</p>
<p>Definition at line <b>228</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_match_fields</h3>
<p>Number of match fields.</p>
<p>Definition at line <b>231</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_actions</h3>
<p>Number of actions.</p>
<p>Definition at line <b>234</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>int default_action_is_const</h3>
<p>Non-zero (true) when the default action is constant, therefore it cannot be changed; zero (false) when the default action not constant, therefore it can be changed.</p>
<p>Definition at line <b>240</b> of file <b>rte_swx_ctl.h</b>.</p> <h3><b>rte_swx_hash_func_t</b> hash_func</h3>
<p>Hash function.</p>
<p>Definition at line <b>243</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t size</h3>
<p>Table size parameter.</p>
<p>Definition at line <b>246</b> of file <b>rte_swx_ctl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
