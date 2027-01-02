---
title: "rte_mtr_error_set(3)"
name: "rte_mtr_error_set"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mtr_error_set/"
description: "rte_mtr_driver.h"
---

<p>rte_mtr_driver.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;rte_errno.h&gt;
#include 'rte_ethdev.h'
#include 'ethdev_driver.h'
#include 'rte_mtr.h'</code></pre><h3>Functions</h3><pre><code>static int rte_mtr_error_set (struct rte_mtr_error *error, int code, enum rte_mtr_error_type type, const void *cause, const char *message)
const struct rte_mtr_ops * rte_mtr_ops_get (uint16_t port_id, struct rte_mtr_error *error)</code></pre><h2>Detailed Description</h2>
<p>RTE Generic Traffic Metering and Policing API (Driver Side)</p>

<p>This file provides implementation helpers for internal use by PMDs, they are not intended to be exposed to applications and are not subject to ABI versioning.</p>
<p>Definition in file <b>rte_mtr_driver.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_mtr_error_set (struct <b>rte_mtr_error</b> * error, int code, enum <b>rte_mtr_error_type</b> type, const void * cause, const char * message) [inline], [static]</h3>
<p>Initialize generic error structure.</p>

<p>This function also sets rte_errno to a given value.</p>

<p><b>Parameters</b></p>
<p><i>error</i> Pointer to error structure (may be NULL).
<br/>
<i>code</i> Related error code (rte_errno).
<br/>
<i>type</i> Cause field and error type.
<br/>
<i>cause</i> Object responsible for the error.
<br/>
<i>message</i> Human-readable error message.</p>
<p><b>Returns</b></p>
<p>Error code.</p>
<p>Definition at line <b>238</b> of file <b>rte_mtr_driver.h</b>.</p> <h3>const struct rte_mtr_ops * rte_mtr_ops_get (uint16_t port_id, struct <b>rte_mtr_error</b> * error)</h3>
<p>Get generic traffic metering and policing operations structure from a port</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The port identifier of the Ethernet device.
<br/>
<i>error</i> Error details</p>
<p><b>Returns</b></p>
<p>The traffic metering and policing operations structure associated with port_id on success, NULL otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
