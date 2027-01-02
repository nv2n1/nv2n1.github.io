---
title: "rte_flow_restore_info_dynflag_register(3)"
name: "rte_flow_restore_info_dynflag_register"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_restore_info_dynflag_register/"
description: "rte_flow_driver.h"
---

<p>rte_flow_driver.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include 'rte_ethdev.h'
#include 'ethdev_driver.h'
#include 'rte_flow.h'</code></pre><h3>Data Structures</h3><p>struct rte_flow_ops</p><h3>Functions</h3><pre><code>const struct rte_flow_ops * rte_flow_ops_get (uint16_t port_id, struct rte_flow_error *error)
int rte_flow_restore_info_dynflag_register (void)</code></pre><h2>Detailed Description</h2>
<p>RTE generic flow API (driver side)</p>

<p>This file provides implementation helpers for internal use by PMDs, they are not intended to be exposed to applications and are not subject to ABI versioning.</p>
<p>Definition in file <b>rte_flow_driver.h</b>.</p> <h2>Function Documentation</h2> <h3>const struct <b>rte_flow_ops</b> * rte_flow_ops_get (uint16_t port_id, struct <b>rte_flow_error</b> * error)</h3>
<p>Get generic flow operations structure from a port.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> Port identifier to query.
<br/>
<i>error</i> Pointer to flow error structure.</p>
<p><b>Returns</b></p>
<p>The flow operations structure associated with port_id, NULL in case of error, in which case rte_errno is set and the error structure contains additional details.</p> <h3>int rte_flow_restore_info_dynflag_register (void )</h3>
<p>Register mbuf dynamic flag for rte_flow_get_restore_info.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
