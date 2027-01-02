---
title: "rte_mbuf_set_platform_mempool_ops(3)"
name: "rte_mbuf_set_platform_mempool_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mbuf_set_platform_mempool_ops/"
description: "rte_mbuf_pool_ops.h"
---

<p>rte_mbuf_pool_ops.h</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>int rte_mbuf_set_platform_mempool_ops (const char *ops_name)
const char * rte_mbuf_platform_mempool_ops (void)
int rte_mbuf_set_user_mempool_ops (const char *ops_name)
const char * rte_mbuf_user_mempool_ops (void)
const char * rte_mbuf_best_mempool_ops (void)</code></pre><h2>Detailed Description</h2>
<p>RTE Mbuf Pool Ops</p>

<p>These APIs are for configuring the mbuf pool ops names to be largely used by <b>rte_pktmbuf_pool_create()</b>. However, this can also be used to set and inquire the best mempool ops available.</p>
<p>Definition in file <b>rte_mbuf_pool_ops.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_mbuf_set_platform_mempool_ops (const char * ops_name)</h3>
<p>Set the platform supported pktmbuf HW mempool ops name</p>

<p>This function allow the HW to register the actively supported HW mempool ops_name. Only one HW mempool ops can be registered at any point of time.</p>

<p><b>Parameters</b></p>
<p><i>ops_name</i></p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>const char * rte_mbuf_platform_mempool_ops (void )</h3>
<p>Get configured platform supported pktmbuf HW mempool ops name</p>

<p>This function returns the platform supported mempool ops name.</p>

<p><b>Returns</b></p> <ul> <li>On success, platform pool ops name.</li> <li>On failure, NULL.</li>
</ul> <h3>int rte_mbuf_set_user_mempool_ops (const char * ops_name)</h3>
<p>Set the user preferred pktmbuf mempool ops name</p>

<p>This function can be used by the user to configure user preferred mempool ops name.</p>

<p><b>Parameters</b></p>
<p><i>ops_name</i></p>
<p><b>Returns</b></p> <ul> <li>On success, zero.</li> <li>On failure, a negative value.</li>
</ul> <h3>const char * rte_mbuf_user_mempool_ops (void )</h3>
<p>Get user preferred pool ops name for mbuf</p>

<p>This function returns the user configured mempool ops name.</p>

<p><b>Returns</b></p> <ul> <li>On success, user pool ops name..</li> <li>On failure, NULL.</li>
</ul> <h3>const char * rte_mbuf_best_mempool_ops (void )</h3>
<p>Get the best mempool ops name for pktmbuf.</p>

<p>This function is used to determine the best options for mempool ops for pktmbuf allocations. Following are the priority order:</p>
<dl> 
<dt>1.</dt> 
<dd>User defined, 2. Platform HW supported, 3. Compile time configured. This function is also used by the rte_pktmbuf_pool_create to get the best mempool ops name.</dd>
</dl>
<p><b>Returns</b></p>
<p>returns preferred mbuf pool ops name</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
