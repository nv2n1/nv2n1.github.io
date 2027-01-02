---
title: "rte_mbuf_history_dump_mempool(3)"
name: "rte_mbuf_history_dump_mempool"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mbuf_history_dump_mempool/"
description: "rte_mbuf_history.h"
---

<p>rte_mbuf_history.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_mbuf_dyn.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_MBUF_HISTORY_BITS 4
#define RTE_MBUF_HISTORY_MAX (sizeof(rte_mbuf_history_t) * 8 / RTE_MBUF_HISTORY_BITS)</code></pre><h3>Enumerations</h3><p>enum rte_mbuf_history_op { RTE_MBUF_HISTORY_OP_NEVER = 0, RTE_MBUF_HISTORY_OP_LIB_FREE = 1, RTE_MBUF_HISTORY_OP_PMD_FREE = 2, RTE_MBUF_HISTORY_OP_APP_FREE = 3, RTE_MBUF_HISTORY_OP_LIB_ALLOC = 4, RTE_MBUF_HISTORY_OP_PMD_ALLOC = 5, RTE_MBUF_HISTORY_OP_APP_ALLOC = 6, RTE_MBUF_HISTORY_OP_RX = 7, RTE_MBUF_HISTORY_OP_TX = 8, RTE_MBUF_HISTORY_OP_TX_PREP = 9, RTE_MBUF_HISTORY_OP_TX_BUSY = 10, RTE_MBUF_HISTORY_OP_ENQUEUE = 11, RTE_MBUF_HISTORY_OP_DEQUEUE = 12, RTE_MBUF_HISTORY_OP_USR2 = 14, RTE_MBUF_HISTORY_OP_USR1 = 15, RTE_MBUF_HISTORY_OP_MAX = 16 }</p><h3>Functions</h3><pre><code>__rte_experimental void rte_mbuf_history_init (void)
static void rte_mbuf_history_mark (struct rte_mbuf *m, enum rte_mbuf_history_op op)
static void rte_mbuf_history_mark_bulk (struct rte_mbuf *const *mbufs, unsigned int count, enum rte_mbuf_history_op op)
__rte_experimental void rte_mbuf_history_dump (FILE *f, const struct rte_mbuf *m)
__rte_experimental void rte_mbuf_history_dump_mempool (FILE *f, struct rte_mempool *mp)
__rte_experimental void rte_mbuf_history_dump_all (FILE *f)</code></pre><h3>Variables</h3><p>int rte_mbuf_history_field_offset</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>These functions allow to track history of mbuf objects using a dynamic field.</p>

<p>It tracks the lifecycle of mbuf objects through the system with a fixed set of predefined events to maintain performance.</p>

<p>The history is stored as an atomic value (64-bit) in a dynamic field of the mbuf, with each event encoded in 4 bits, allowing up to 16 events to be tracked. Atomic operations ensure thread safety for cloned mbufs accessed by multiple lcores.</p>

<p>After dumping the history in a file, the script dpdk-mbuf-history-parser.py can be used for parsing.</p>
<p>Definition in file <b>rte_mbuf_history.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MBUF_HISTORY_BITS 4</h3>
<p>Number of bits for each history operation.</p>
<p>Definition at line <b>43</b> of file <b>rte_mbuf_history.h</b>.</p> <h3>#define RTE_MBUF_HISTORY_MAX (sizeof(rte_mbuf_history_t) * 8 / <b>RTE_MBUF_HISTORY_BITS</b>)</h3>
<p>Maximum number of history operations that can be stored.</p>
<p>Definition at line <b>48</b> of file <b>rte_mbuf_history.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_mbuf_history_op</b></h3>
<p>History operation types.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_MBUF_HISTORY_OP_NEVER </i></b></dt> 
<dd>Initial state - never allocated</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_LIB_FREE </i></b></dt> 
<dd>Freed back to pool</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_PMD_FREE </i></b></dt> 
<dd>Freed by PMD</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_APP_FREE </i></b></dt> 
<dd>Freed by application</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_LIB_ALLOC </i></b></dt> 
<dd>Allocation in mbuf library</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_PMD_ALLOC </i></b></dt> 
<dd>Allocated by PMD for Rx</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_APP_ALLOC </i></b></dt> 
<dd>Allocated by application</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_RX </i></b></dt> 
<dd>Received</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_TX </i></b></dt> 
<dd>Sent</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_TX_PREP </i></b></dt> 
<dd>Being prepared before Tx</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_TX_BUSY </i></b></dt> 
<dd>Returned due to Tx busy</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_ENQUEUE </i></b></dt> 
<dd>Enqueued for processing</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_DEQUEUE </i></b></dt> 
<dd>Dequeued for processing</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_USR2 </i></b></dt> 
<dd>Application-defined event 2</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_USR1 </i></b></dt> 
<dd>Application-defined event 1</dd> 
<dt><b><i>RTE_MBUF_HISTORY_OP_MAX </i></b></dt> 
<dd>Maximum number of operation types</dd>
</dl>
<p>Definition at line <b>53</b> of file <b>rte_mbuf_history.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_experimental void rte_mbuf_history_init (void )</h3>
<p>Initialize the mbuf history system.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>This function registers the dynamic field for mbuf history tracking. It should be called once during application initialization.</p>

<p>Note: This function is called by rte_pktmbuf_pool_create, so explicit invocation is usually not required.</p> <h3>void rte_mbuf_history_mark (struct <b>rte_mbuf</b> * m, enum <b>rte_mbuf_history_op</b> op) [inline], [static]</h3>
<p>Mark an mbuf with a history event.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>Parameters</b></p>
<p><i>m</i> Pointer to the mbuf.
<br/>
<i>op</i> The operation to record.</p>
<p>Definition at line <b>105</b> of file <b>rte_mbuf_history.h</b>.</p> <h3>void rte_mbuf_history_mark_bulk (struct <b>rte_mbuf</b> *const * mbufs, unsigned int count, enum <b>rte_mbuf_history_op</b> op) [inline], [static]</h3>
<p>Mark multiple mbufs with a history event.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>Parameters</b></p>
<p><i>mbufs</i> Array of mbuf pointers.
<br/>
<i>count</i> Number of mbufs to mark.
<br/>
<i>op</i> The operation to record.</p>
<p>Definition at line <b>142</b> of file <b>rte_mbuf_history.h</b>.</p> <h3>__rte_experimental void rte_mbuf_history_dump (FILE * f, const struct <b>rte_mbuf</b> * m)</h3>
<p>Dump mbuf history for a single mbuf to a file.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p> <p><b>Parameters</b></p>
<p><i>f</i> File pointer to write the history to.
<br/>
<i>m</i> Pointer to the mbuf to dump history for.</p> <h3>__rte_experimental void rte_mbuf_history_dump_mempool (FILE * f, struct <b>rte_mempool</b> * mp)</h3>
<p>Dump mbuf history statistics for a single mempool to a file.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>Parameters</b></p>
<p><i>f</i> File pointer to write the history statistics to.
<br/>
<i>mp</i> Pointer to the mempool to dump history for.</p> <h3>__rte_experimental void rte_mbuf_history_dump_all (FILE * f)</h3>
<p>Dump mbuf history statistics for all mempools to a file.</p>

<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p><b>Parameters</b></p>
<p><i>f</i> File pointer to write the history statistics to.</p> <h2>Variable Documentation</h2> <h3>int rte_mbuf_history_field_offset [extern]</h3>
<p>Global offset for the history dynamic field (set during initialization).</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
