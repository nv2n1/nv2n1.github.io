---
title: "rte_ring_queue_behavior(3)"
name: "rte_ring_queue_behavior"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ring_queue_behavior/"
description: "rte_ring_core.h"
---

<p>rte_ring_core.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdalign.h&gt;
#include &lt;stdio.h&gt;
#include &lt;stdint.h&gt;
#include &lt;string.h&gt;
#include &lt;errno.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_memory.h&gt;
#include &lt;rte_lcore.h&gt;
#include &lt;rte_atomic.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_memzone.h&gt;
#include &lt;rte_pause.h&gt;
#include &lt;rte_debug.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ring_headtail struct rte_ring union rte_ring::__rte_cache_aligned</p><h3>Macros</h3><pre><code>#define RTE_RING_NAMESIZE
#define RING_F_SP_ENQ 0x0001
#define RING_F_SC_DEQ 0x0002
#define RING_F_EXACT_SZ 0x0004
#define RTE_RING_SZ_MASK (0x7fffffffU)
#define RING_F_MP_RTS_ENQ 0x0008
#define RING_F_MC_RTS_DEQ 0x0010
#define RING_F_MP_HTS_ENQ 0x0020
#define RING_F_MC_HTS_DEQ 0x0040</code></pre><h3>Enumerations</h3><p>enum rte_ring_queue_behavior { RTE_RING_QUEUE_FIXED = 0, RTE_RING_QUEUE_VARIABLE } enum rte_ring_sync_type { RTE_RING_SYNC_MT, RTE_RING_SYNC_ST, RTE_RING_SYNC_MT_RTS, RTE_RING_SYNC_MT_HTS }</p><h2>Detailed Description</h2>
<p>This file contains definition of RTE ring structure itself, init flags and some related macros. For majority of DPDK entities, it is not recommended to include this file directly, use include &lt;<b>rte_ring.h</b>&gt; or &lt;<b>rte_ring_elem.h</b>&gt; instead.</p>
<p>Definition in file <b>rte_ring_core.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_RING_NAMESIZE</h3>
<p><b>Value:</b></p>
<pre>               (RTE_MEMZONE_NAMESIZE - \
               sizeof(RTE_RING_MZ_PREFIX) + 1)</pre>

<p>The maximum length of a ring name.</p>
<p>Definition at line <b>49</b> of file <b>rte_ring_core.h</b>.</p> <h3>#define RING_F_SP_ENQ 0x0001</h3>
<p>The default enqueue is &quot;single-producer&quot;.</p>
<p>Definition at line <b>147</b> of file <b>rte_ring_core.h</b>.</p> <h3>#define RING_F_SC_DEQ 0x0002</h3>
<p>The default dequeue is &quot;single-consumer&quot;.</p>
<p>Definition at line <b>148</b> of file <b>rte_ring_core.h</b>.</p> <h3>#define RING_F_EXACT_SZ 0x0004</h3>
<p>Ring is to hold exactly requested number of entries. Without this flag set, the ring size requested must be a power of 2, and the usable space will be that size - 1. With the flag, the requested size will be rounded up to the next power of two, but the usable space will be exactly that requested. Worst case, if a power-of-2 size is requested, half the ring space will be wasted.</p>
<p>Definition at line <b>157</b> of file <b>rte_ring_core.h</b>.</p> <h3>#define RTE_RING_SZ_MASK (0x7fffffffU)</h3>
<p>Ring size mask</p>
<p>Definition at line <b>158</b> of file <b>rte_ring_core.h</b>.</p> <h3>#define RING_F_MP_RTS_ENQ 0x0008</h3>
<p>The default enqueue is &quot;MP RTS&quot;.</p>
<p>Definition at line <b>160</b> of file <b>rte_ring_core.h</b>.</p> <h3>#define RING_F_MC_RTS_DEQ 0x0010</h3>
<p>The default dequeue is &quot;MC RTS&quot;.</p>
<p>Definition at line <b>161</b> of file <b>rte_ring_core.h</b>.</p> <h3>#define RING_F_MP_HTS_ENQ 0x0020</h3>
<p>The default enqueue is &quot;MP HTS&quot;.</p>
<p>Definition at line <b>163</b> of file <b>rte_ring_core.h</b>.</p> <h3>#define RING_F_MC_HTS_DEQ 0x0040</h3>
<p>The default dequeue is &quot;MC HTS&quot;.</p>
<p>Definition at line <b>164</b> of file <b>rte_ring_core.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_ring_queue_behavior</b></h3>
<p>enqueue/dequeue behavior types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_RING_QUEUE_FIXED </i></b></dt> 
<dd>Enq/Deq a fixed number of items from a ring</dd> 
<dt><b><i>RTE_RING_QUEUE_VARIABLE </i></b></dt> 
<dd>Enq/Deq as many items as possible from ring</dd>
</dl>
<p>Definition at line <b>40</b> of file <b>rte_ring_core.h</b>.</p> <h3>enum <b>rte_ring_sync_type</b></h3>
<p>prod/cons sync types</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_RING_SYNC_MT </i></b></dt> 
<dd>multi-thread safe (default mode)</dd> 
<dt><b><i>RTE_RING_SYNC_ST </i></b></dt> 
<dd>single thread only</dd> 
<dt><b><i>RTE_RING_SYNC_MT_RTS </i></b></dt> 
<dd>multi-thread relaxed tail sync</dd> 
<dt><b><i>RTE_RING_SYNC_MT_HTS </i></b></dt> 
<dd>multi-thread head/tail sync</dd>
</dl>
<p>Definition at line <b>53</b> of file <b>rte_ring_core.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
