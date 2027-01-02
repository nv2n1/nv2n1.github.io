---
title: "rte_table_action_meter_profile(3)"
name: "rte_table_action_meter_profile"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_table_action_meter_profile/"
description: "rte_table_action_meter_profile"
---

<p>rte_table_action_meter_profile</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_table_action.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_table_action_meter_algorithm alg</p><h2>Detailed Description</h2>
<p>Traffic metering profile (configuration template).</p>
<p>Definition at line <b>225</b> of file <b>rte_table_action.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_table_action_meter_algorithm</b> alg</h3>
<p>Traffic metering algorithm.</p>
<p>Definition at line <b>227</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_meter_srtcm_params</b> srtcm</h3>
<p>Only valid when <i>alg</i> is set to srTCM - IETF RFC 2697.</p>
<p>Definition at line <b>231</b> of file <b>rte_table_action.h</b>.</p> <h3>struct <b>rte_meter_trtcm_params</b> trtcm</h3>
<p>Only valid when <i>alg</i> is set to trTCM - IETF RFC 2698.</p>
<p>Definition at line <b>234</b> of file <b>rte_table_action.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
