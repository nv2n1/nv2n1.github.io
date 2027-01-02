---
title: "rte_graph_feature_arc_is_any_feature_enabled(3)"
name: "rte_graph_feature_arc_is_any_feature_enabled"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_graph_feature_arc_is_any_feature_enabled/"
description: "rte_graph_feature_arc_worker.h"
---

<p>rte_graph_feature_arc_worker.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#include &lt;rte_graph_feature_arc.h&gt;
#include &lt;rte_bitops.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_mbuf_dyn.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_graph_feature_arc struct rte_feature_arc_main struct rte_graph_feature_data struct rte_graph_feature_arc_mbuf_dynfields</p><h3>Macros</h3><pre><code>#define RTE_GRAPH_FEATURE_ARC_DYNFIELD_NAME '__rte_graph_feature_arc_mbuf_dynfield'
#define RTE_GRAPH_FEATURE_DATA_SIZE_LOG2 3
#define RTE_GRAPH_FEATURE_DATA_NUM_PER_FEATURE(arc)
#define RTE_GRAPH_FEATURE_TO_FEATURE_DATA(arc, feature, index)</code></pre><h3>Typedefs</h3><pre><code>typedef struct rte_feature_arc_main rte_graph_feature_arc_main_t</code></pre><h3>Functions</h3><pre><code>static __rte_experimental __rte_always_inline struct rte_graph_feature_arc_mbuf_dynfields * rte_graph_feature_arc_mbuf_dynfields_get (struct rte_mbuf *mbuf, const int dyn_offset)
static __rte_experimental __rte_always_inline int rte_graph_feature_is_valid (rte_graph_feature_t feature)
static __rte_experimental __rte_always_inline int rte_graph_feature_data_is_valid (rte_graph_feature_data_t feature_data)
static __rte_experimental __rte_always_inline struct rte_graph_feature_arc * rte_graph_feature_arc_get (rte_graph_feature_arc_t arc)
static __rte_experimental __rte_always_inline struct rte_graph_feature_data * __rte_graph_feature_data_get (struct rte_graph_feature_arc *arc, rte_graph_feature_data_t fdata)
static __rte_experimental __rte_always_inline rte_edge_t __rte_graph_feature_data_edge_get (struct rte_graph_feature_data *fdata)
static __rte_experimental __rte_always_inline uint16_t __rte_graph_feature_data_app_cookie_get (struct rte_graph_feature_data *fdata)
static __rte_experimental __rte_always_inline rte_graph_feature_data_t __rte_graph_feature_data_next_feature_get (struct rte_graph_feature_data *fdata)
static __rte_experimental __rte_always_inline uint16_t rte_graph_feature_data_app_cookie_get (struct rte_graph_feature_arc *arc, rte_graph_feature_data_t fdata)
static __rte_experimental __rte_always_inline int rte_graph_feature_data_next_feature_get (struct rte_graph_feature_arc *arc, rte_graph_feature_data_t *fdata, rte_edge_t *next_edge)
static __rte_experimental __rte_always_inline struct rte_graph_feature_data * rte_graph_feature_data_get (struct rte_graph_feature_arc *arc, rte_graph_feature_data_t fdata)
static __rte_experimental __rte_always_inline int rte_graph_feature_data_first_feature_get (struct rte_graph_feature_arc *arc, uint32_t index, rte_graph_feature_data_t *fdata, rte_edge_t *edge)
static __rte_experimental __rte_always_inline uint64_t rte_graph_feature_arc_is_any_feature_enabled (struct rte_graph_feature_arc *arc)
static __rte_experimental __rte_always_inline void rte_graph_feature_arc_prefetch (struct rte_graph_feature_arc *arc)
static __rte_experimental __rte_always_inline void rte_graph_feature_arc_feature_data_prefetch (struct rte_graph_feature_arc *arc, rte_graph_feature_data_t fdata)</code></pre><h3>Variables</h3><p>rte_graph_feature_arc_main_t * __rte_graph_feature_arc_main</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> All functions in this file may be changed or removed without prior notice.</p>
<p>Fast path Graph feature arc API</p>
<p>Definition in file <b>rte_graph_feature_arc_worker.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_GRAPH_FEATURE_ARC_DYNFIELD_NAME '__rte_graph_feature_arc_mbuf_dynfield'</h3>
<p>Name of dynamic mbuf field offset registered in <b>rte_graph_feature_arc_init()</b></p>
<p>Definition at line <b>262</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>#define RTE_GRAPH_FEATURE_DATA_SIZE_LOG2 3</h3>
<p>log2(sizeof (struct rte_graph_feature_data))</p>
<p>Definition at line <b>265</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>#define RTE_GRAPH_FEATURE_DATA_NUM_PER_FEATURE( arc)</h3>
<p><b>Value:</b></p>
<pre>    (arc-&gt;feature_size &gt;&gt; RTE_GRAPH_FEATURE_DATA_SIZE_LOG2)</pre>

<p>Number of struct <b>rte_graph_feature_data</b> per feature</p>
<p>Definition at line <b>268</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>#define RTE_GRAPH_FEATURE_TO_FEATURE_DATA( arc, feature, index)</h3>
<p><b>Value:</b></p>
<pre>        ((rte_graph_feature_data_t)                 \
         ((RTE_GRAPH_FEATURE_DATA_NUM_PER_FEATURE(arc) * (feature)) + (index)))</pre>

<p>Get <b>rte_graph_feature_data_t</b> from <b>rte_graph_feature_t</b></p>
<p>Definition at line <b>272</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> struct <b>rte_feature_arc_main</b> <b>rte_graph_feature_arc_main_t</b></h3>
<p>Feature arc main object</p>

<p>Holds all feature arcs created by application</p> <h2>Function Documentation</h2> <h3>__rte_experimental <b>__rte_always_inline</b> struct <b>rte_graph_feature_arc_mbuf_dynfields</b> * rte_graph_feature_arc_mbuf_dynfields_get (struct <b>rte_mbuf</b> * mbuf, const int dyn_offset) [static]</h3>
<p>Get dynfield offset to feature arc specific fields in mbuf</p>

<p>Feature arc mbuf dynamic field is separate to utilize mbuf-&gt;dynfield2 instead of dynfield1</p>

<p>This arc specific dynamic offset is registered as part of <b>rte_graph_feature_arc_init()</b> and copied in each arc for fast path access. This avoids node maintaining dynamic offset for feature arc and if we are lucky, field would be allocated from mbuf-&gt;dynfield2. Otherwise each node has to maintain at least two dynamic offset in fast path</p>

<p><b>Parameters</b></p>
<p><i>mbuf</i> Pointer to mbuf
<br/>
<i>dyn_offset</i> Retrieved from arc-&gt;mbuf_dyn_offset</p>
<p><b>Returns</b></p>
<p>NULL: On Failure Non-NULL pointer on Success</p>
<p>Definition at line <b>307</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> int rte_graph_feature_is_valid (<b>rte_graph_feature_t</b> feature) [static]</h3>
<p>API to know if feature is valid or not</p>

<p><b>Parameters</b></p>
<p><i>feature</i> <b>rte_graph_feature_t</b></p>
<p><b>Returns</b></p>
<p>1: If feature is valid 0: If feature is invalid</p>
<p>Definition at line <b>326</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> int rte_graph_feature_data_is_valid (<b>rte_graph_feature_data_t</b> feature_data) [static]</h3>
<p>API to know if feature data is valid or not</p>

<p><b>Parameters</b></p>
<p><i>feature_data</i> <b>rte_graph_feature_data_t</b></p>
<p><b>Returns</b></p>
<p>1: If feature data is valid 0: If feature data is invalid</p>
<p>Definition at line <b>343</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> struct <b>rte_graph_feature_arc</b> * rte_graph_feature_arc_get (<b>rte_graph_feature_arc_t</b> arc) [static]</h3>
<p>Get pointer to feature arc object from <b>rte_graph_feature_arc_t</b></p>

<p><b>Parameters</b></p>
<p><i>arc</i> feature arc</p>
<p><b>Returns</b></p>
<p>NULL: On Failure Non-NULL pointer on Success</p>
<p>Definition at line <b>360</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> struct <b>rte_graph_feature_data</b> * __rte_graph_feature_data_get (struct <b>rte_graph_feature_arc</b> * arc, <b>rte_graph_feature_data_t</b> fdata) [static]</h3>
<p>Get <b>rte_graph_feature_t</b> from feature arc object without any checks</p>

<p><b>Parameters</b></p>
<p><i>arc</i> feature arc
<br/>
<i>fdata</i> feature data object</p>
<p><b>Returns</b></p>
<p>Pointer to feature data object</p>
<p>Definition at line <b>387</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> <b>rte_edge_t</b> __rte_graph_feature_data_edge_get (struct <b>rte_graph_feature_data</b> * fdata) [static]</h3>
<p>Get next edge from feature data pointer, without any check</p>

<p><b>Parameters</b></p>
<p><i>fdata</i> feature data object</p>
<p><b>Returns</b></p>
<p>next edge</p>
<p>Definition at line <b>405</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> uint16_t __rte_graph_feature_data_app_cookie_get (struct <b>rte_graph_feature_data</b> * fdata) [static]</h3>
<p>Get app_cookie from feature data pointer, without any check</p>

<p><b>Parameters</b></p>
<p><i>fdata</i> feature data object</p>
<p><b>Returns</b></p>
<p>app_cookie set by caller in <b>rte_graph_feature_enable()</b> API</p>
<p>Definition at line <b>421</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> <b>rte_graph_feature_data_t</b> __rte_graph_feature_data_next_feature_get (struct <b>rte_graph_feature_data</b> * fdata) [static]</h3>
<p>Get next_enabled_feature_data from pointer to feature data, without any check</p>

<p><b>Parameters</b></p>
<p><i>fdata</i> feature data object</p>
<p><b>Returns</b></p>
<p>next enabled feature data from this feature data</p>
<p>Definition at line <b>437</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> uint16_t rte_graph_feature_data_app_cookie_get (struct <b>rte_graph_feature_arc</b> * arc, <b>rte_graph_feature_data_t</b> fdata) [static]</h3>
<p>Get app_cookie from feature data object with checks</p>

<p><b>Parameters</b></p>
<p><i>arc</i> feature arc
<br/>
<i>fdata</i> feature data object</p>
<p><b>Returns</b></p>
<p>app_cookie set by caller in <b>rte_graph_feature_enable()</b> API</p>
<p>Definition at line <b>456</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> int rte_graph_feature_data_next_feature_get (struct <b>rte_graph_feature_arc</b> * arc, <b>rte_graph_feature_data_t</b> * fdata, <b>rte_edge_t</b> * next_edge) [static]</h3>
<p>Get next_enabled_feature_data from current feature data object with checks</p>

<p><b>Parameters</b></p>
<p><i>arc</i> feature arc
<br/>
<i>fdata</i> Pointer to feature data object
<br/>
<i>next_edge</i> next_edge from current feature to next enabled feature</p>
<p><b>Returns</b></p>
<p>1: if next feature enabled on index 0: if no feature is enabled on index</p>
<p>Definition at line <b>483</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> struct <b>rte_graph_feature_data</b> * rte_graph_feature_data_get (struct <b>rte_graph_feature_arc</b> * arc, <b>rte_graph_feature_data_t</b> fdata) [static]</h3>
<p>Get struct <b>rte_graph_feature_data</b> from rte_graph_feature_dat_t</p>

<p><b>Parameters</b></p>
<p><i>arc</i> feature arc
<br/>
<i>fdata</i> feature data object</p>
<p><b>Returns</b></p>
<p>NULL: On Failure Non-NULL pointer on Success</p>
<p>Definition at line <b>511</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> int rte_graph_feature_data_first_feature_get (struct <b>rte_graph_feature_arc</b> * arc, uint32_t index, <b>rte_graph_feature_data_t</b> * fdata, <b>rte_edge_t</b> * edge) [static]</h3>
<p>Get feature data corresponding to first enabled feature on index</p>
<p><b>Parameters</b></p>
<p><i>arc</i> feature arc
<br/>
<i>index</i> Interface index
<br/>
<i>fdata</i> feature data object
<br/>
<i>edge</i> rte_edge object</p>
<p><b>Returns</b></p>
<p>1: if any feature enabled on index, return corresponding valid feature data 0: if no feature is enabled on index</p>
<p>Definition at line <b>539</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> uint64_t rte_graph_feature_arc_is_any_feature_enabled (struct <b>rte_graph_feature_arc</b> * arc) [static]</h3>
<p>Fast path API to check if any feature enabled on a feature arc Typically from arc-&gt;start_node process function</p>

<p><b>Parameters</b></p>
<p><i>arc</i> Feature arc object</p>
<p><b>Returns</b></p>
<p>0: If no feature enabled Non-Zero: Bitmask of features enabled.</p>
<p>Definition at line <b>580</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> void rte_graph_feature_arc_prefetch (struct <b>rte_graph_feature_arc</b> * arc) [static]</h3>
<p>Prefetch feature arc fast path cache line</p>

<p><b>Parameters</b></p>
<p><i>arc</i> RTE_GRAPH feature arc object</p>
<p>Definition at line <b>597</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h3>__rte_experimental <b>__rte_always_inline</b> void rte_graph_feature_arc_feature_data_prefetch (struct <b>rte_graph_feature_arc</b> * arc, <b>rte_graph_feature_data_t</b> fdata) [static]</h3>
<p>Prefetch feature data related fast path cache line</p>

<p><b>Parameters</b></p>
<p><i>arc</i> RTE_GRAPH feature arc object
<br/>
<i>fdata</i> Pointer to feature data object</p>
<p>Definition at line <b>612</b> of file <b>rte_graph_feature_arc_worker.h</b>.</p> <h2>Variable Documentation</h2> <h3><b>rte_graph_feature_arc_main_t</b>* __rte_graph_feature_arc_main [extern]</h3>
<p>extern variables</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
