---
title: "rte_swx_ctl_pipeline_info(3)"
name: "rte_swx_ctl_pipeline_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ctl_pipeline_info/"
description: "rte_swx_ctl_pipeline_info"
---

<p>rte_swx_ctl_pipeline_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ctl.h&gt;</code></pre><h3>Data Fields</h3><p>char name [RTE_SWX_CTL_NAME_SIZE] uint32_t n_ports_in uint32_t n_ports_out uint32_t n_mirroring_slots uint32_t n_mirroring_sessions uint32_t n_actions uint32_t n_tables uint32_t n_selectors uint32_t n_learners uint32_t n_regarrays uint32_t n_metarrays uint32_t n_rss</p><h2>Detailed Description</h2>
<p>Pipeline info.</p>
<p>Definition at line <b>37</b> of file <b>rte_swx_ctl.h</b>.</p> <h2>Field Documentation</h2> <h3>char name[<b>RTE_SWX_CTL_NAME_SIZE</b>]</h3>
<p>Pipeline name.</p>
<p>Definition at line <b>39</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_ports_in</h3>
<p>Number of input ports.</p>
<p>Definition at line <b>42</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_ports_out</h3>
<p>Number of input ports.</p>
<p>Definition at line <b>45</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_mirroring_slots</h3>
<p>Number of packet mirroring slots.</p>
<p>Definition at line <b>48</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_mirroring_sessions</h3>
<p>Number of packet mirroring sessions.</p>
<p>Definition at line <b>51</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_actions</h3>
<p>Number of actions.</p>
<p>Definition at line <b>54</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_tables</h3>
<p>Number of tables.</p>
<p>Definition at line <b>57</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_selectors</h3>
<p>Number of selector tables.</p>
<p>Definition at line <b>60</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_learners</h3>
<p>Number of learner tables.</p>
<p>Definition at line <b>63</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_regarrays</h3>
<p>Number of register arrays.</p>
<p>Definition at line <b>66</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_metarrays</h3>
<p>Number of meter arrays.</p>
<p>Definition at line <b>69</b> of file <b>rte_swx_ctl.h</b>.</p> <h3>uint32_t n_rss</h3>
<p>Number of RSS objects.</p>
<p>Definition at line <b>72</b> of file <b>rte_swx_ctl.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
