---
title: "rte_swx_ctl_learner_info(3)"
name: "rte_swx_ctl_learner_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ctl_learner_info/"
description: "rte_swx_ctl_learner_info"
---

<p>rte_swx_ctl_learner_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ctl.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_SWX_CTL_NAME_SIZE] uint32_t n_match_fields uint32_t n_actions int default_action_is_const uint32_t size uint32_t n_key_timeouts</p><h2>Detailed Description</h2>
<p>Learner table info.</p>
<p>Definition at line <b>542</b> of file <b>rte_swx_ctl.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_SWX_CTL_NAME_SIZE</b>]</h3>
<p>Learner table name.</p>
<p>Definition at line <b>544</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_match_fields</h3>
<p>Number of match fields.</p>
<p>Definition at line <b>547</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_actions</h3>
<p>Number of actions.</p>
<p>Definition at line <b>550</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>int default_action_is_const</h3>
<p>Non-zero (true) when the default action is constant, therefore it cannot be changed; zero (false) when the default action not constant, therefore it can be changed.</p>
<p>Definition at line <b>556</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t size</h3>
<p>Learner table size parameter.</p>
<p>Definition at line <b>559</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_key_timeouts</h3>
<p>Number of possible key timeout values.</p>
<p>Definition at line <b>562</b> of file <b>rte_swx_ctl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
