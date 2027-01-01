---
title: "rte_fib6_rcu_config(3)"
name: "rte_fib6_rcu_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_fib6_rcu_config/"
description: "rte_fib6_rcu_config"
---

<p>rte_fib6_rcu_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_fib6.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_rcu_qsbr * v enum rte_fib6_qsbr_mode mode uint32_t dq_size uint32_t reclaim_thd uint32_t reclaim_max</p><h2>Detailed Description</h2>
<p>FIB RCU QSBR configuration structure.</p>
<p>Definition at line <b>103</b> of file <b>rte_fib6.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_rcu_qsbr* v</h3>
<p>RCU QSBR variable.</p>
<p>Definition at line <b>105</b> of file <b>rte_fib6.h</b>.</p> <h3>enum <b>rte_fib6_qsbr_mode</b> mode</h3>
<p>Mode of RCU QSBR. See RTE_FIB6_QSBR_MODE_*. Default: RTE_FIB6_QSBR_MODE_DQ, create defer queue for reclaim.</p>
<p>Definition at line <b>109</b> of file <b>rte_fib6.h</b>.</p> <h3>uint32_t dq_size</h3>
<p>RCU defer queue size. Default: RTE_FIB6_RCU_DQ_RECLAIM_SZ.</p>
<p>Definition at line <b>113</b> of file <b>rte_fib6.h</b>.</p> <h3>uint32_t reclaim_thd</h3>
<p>Threshold to trigger auto reclaim.</p>
<p>Definition at line <b>115</b> of file <b>rte_fib6.h</b>.</p> <h3>uint32_t reclaim_max</h3>
<p>Max entries to reclaim in one go. Default: RTE_FIB6_RCU_DQ_RECLAIM_MAX.</p>
<p>Definition at line <b>119</b> of file <b>rte_fib6.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
