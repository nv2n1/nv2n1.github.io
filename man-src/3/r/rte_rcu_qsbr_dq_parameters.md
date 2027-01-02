---
title: "rte_rcu_qsbr_dq_parameters(3)"
name: "rte_rcu_qsbr_dq_parameters"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rcu_qsbr_dq_parameters/"
description: "rte_rcu_qsbr_dq_parameters"
---

<p>rte_rcu_qsbr_dq_parameters</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_rcu_qsbr.h&gt;</code></pre><h3>Data Fields</h3><p>const char * name uint32_t flags uint32_t size uint32_t esize uint32_t trigger_reclaim_limit uint32_t max_reclaim_size rte_rcu_qsbr_free_resource_t free_fn void * p struct rte_rcu_qsbr * v</p><h2>Detailed Description</h2>
<p>Parameters used when creating the defer queue.</p>
<p>Definition at line <b>148</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* name</h3>
<p>Name of the queue.</p>
<p>Definition at line <b>149</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3>uint32_t flags</h3>
<p>Flags to control API behaviors</p>
<p>Definition at line <b>151</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3>uint32_t size</h3>
<p>Number of entries in queue. Typically, this will be the same as the maximum number of entries supported in the lock free data structure. Data structures with unbounded number of entries is not supported currently.</p>
<p>Definition at line <b>153</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3>uint32_t esize</h3>
<p>Size (in bytes) of each element in the defer queue. This has to be multiple of 4B.</p>
<p>Definition at line <b>160</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3>uint32_t trigger_reclaim_limit</h3>
<p>Trigger automatic reclamation after the defer queue has at least these many resources waiting. This auto reclamation is triggered in rte_rcu_qsbr_dq_enqueue API call. If this is greater than 'size', auto reclamation is not triggered. If this is set to 0, auto reclamation is triggered in every call to rte_rcu_qsbr_dq_enqueue API.</p>
<p>Definition at line <b>164</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3>uint32_t max_reclaim_size</h3>
<p>When automatic reclamation is enabled, reclaim at the max these many resources. This should contain a valid value, if auto reclamation is on. Setting this to 'size' or greater will reclaim all possible resources currently on the defer queue.</p>
<p>Definition at line <b>174</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3><b>rte_rcu_qsbr_free_resource_t</b> free_fn</h3>
<p>Function to call to free the resource.</p>
<p>Definition at line <b>180</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3>void* p</h3>
<p>Pointer passed to the free function. Typically, this is the pointer to the data structure to which the resource to free belongs. This can be NULL.</p>
<p>Definition at line <b>182</b> of file <b>rte_rcu_qsbr.h</b>.</p> <h3>struct rte_rcu_qsbr* v</h3>
<p>RCU QSBR variable to use for this defer queue</p>
<p>Definition at line <b>187</b> of file <b>rte_rcu_qsbr.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
