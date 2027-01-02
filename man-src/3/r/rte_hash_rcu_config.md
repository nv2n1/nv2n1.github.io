---
title: "rte_hash_rcu_config(3)"
name: "rte_hash_rcu_config"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_hash_rcu_config/"
description: "rte_hash_rcu_config"
---

<p>rte_hash_rcu_config</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_hash.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_rcu_qsbr * v enum rte_hash_qsbr_mode mode uint32_t dq_size uint32_t trigger_reclaim_limit uint32_t max_reclaim_size void * key_data_ptr rte_hash_free_key_data free_key_data_func</p><h2>Detailed Description</h2>
<p>HASH RCU QSBR configuration structure.</p>
<p>Definition at line <b>102</b> of file <b>rte_hash.h</b>.</p> <h2>Field Documentation</h2> <h3>struct rte_rcu_qsbr* v</h3>
<p>RCU QSBR variable.</p>
<p>Definition at line <b>103</b> of file <b>rte_hash.h</b>.</p> <h3>enum <b>rte_hash_qsbr_mode</b> mode</h3>
<p>Mode of RCU QSBR. RTE_HASH_QSBR_MODE_xxx '0' for default: create defer queue for reclaim.</p>
<p>Definition at line <b>104</b> of file <b>rte_hash.h</b>.</p> <h3>uint32_t dq_size</h3>
<p>RCU defer queue size. default: total hash table entries.</p>
<p>Definition at line <b>108</b> of file <b>rte_hash.h</b>.</p> <h3>uint32_t trigger_reclaim_limit</h3>
<p>Threshold to trigger auto reclaim.</p>
<p>Definition at line <b>112</b> of file <b>rte_hash.h</b>.</p> <h3>uint32_t max_reclaim_size</h3>
<p>Max entries to reclaim in one go. default: RTE_HASH_RCU_DQ_RECLAIM_MAX.</p>
<p>Definition at line <b>113</b> of file <b>rte_hash.h</b>.</p> <h3>void* key_data_ptr</h3>
<p>Pointer passed to the free function. Typically, this is the pointer to the data structure to which the resource to free (key-data) belongs. This can be NULL.</p>
<p>Definition at line <b>117</b> of file <b>rte_hash.h</b>.</p> <h3><b>rte_hash_free_key_data</b> free_key_data_func</h3>
<p>Function to call to free the resource (key-data).</p>
<p>Definition at line <b>122</b> of file <b>rte_hash.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
