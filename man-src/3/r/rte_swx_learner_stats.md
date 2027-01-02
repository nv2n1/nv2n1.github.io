---
title: "rte_swx_learner_stats(3)"
name: "rte_swx_learner_stats"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_learner_stats/"
description: "rte_swx_learner_stats"
---

<p>rte_swx_learner_stats</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ctl.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t n_pkts_hit uint64_t n_pkts_miss uint64_t n_pkts_learn_ok uint64_t n_pkts_learn_err uint64_t n_pkts_rearm uint64_t n_pkts_forget uint64_t * n_pkts_action</p><h2>Detailed Description</h2>
<p>Learner table statistics.</p>
<p>Definition at line <b>675</b> of file <b>rte_swx_ctl.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t n_pkts_hit</h3>
<p>Number of packets with lookup hit.</p>
<p>Definition at line <b>677</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint64_t n_pkts_miss</h3>
<p>Number of packets with lookup miss.</p>
<p>Definition at line <b>680</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint64_t n_pkts_learn_ok</h3>
<p>Number of packets with successful learning.</p>
<p>Definition at line <b>683</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint64_t n_pkts_learn_err</h3>
<p>Number of packets with learning error.</p>
<p>Definition at line <b>686</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint64_t n_pkts_rearm</h3>
<p>Number of packets with rearm event.</p>
<p>Definition at line <b>689</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint64_t n_pkts_forget</h3>
<p>Number of packets with forget event.</p>
<p>Definition at line <b>692</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint64_t* n_pkts_action</h3>
<p>Number of packets (with either lookup hit or miss) per pipeline action. Array of pipeline <i>n_actions</i> elements indexed by the pipeline-level <i>action_id</i>, therefore this array has the same size for all the tables within the same pipeline.</p>
<p>Definition at line <b>698</b> of file <b>rte_swx_ctl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
