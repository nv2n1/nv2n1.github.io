---
title: "RTE_LCORE_VAR_ALLOC_SIZE_ALIGN(3)"
name: "rte_lcore_var_alloc_size_align"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_lcore_var_alloc_size_align/"
description: "rte_lcore_var.h"
---

<p>rte_lcore_var.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;
#include &lt;stdalign.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_config.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_lcore.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_LCORE_VAR_HANDLE_TYPE(type)
#define RTE_LCORE_VAR_HANDLE(type, name)
#define RTE_LCORE_VAR_ALLOC_SIZE_ALIGN(handle, size, align)
#define RTE_LCORE_VAR_ALLOC_SIZE(handle, size)
#define RTE_LCORE_VAR_ALLOC(handle)
#define RTE_LCORE_VAR_INIT_SIZE_ALIGN(name, size, align)
#define RTE_LCORE_VAR_INIT_SIZE(name, size)
#define RTE_LCORE_VAR_INIT(name)
#define RTE_LCORE_VAR_LCORE(lcore_id, handle)
#define RTE_LCORE_VAR(handle)
#define RTE_LCORE_VAR_FOREACH(lcore_id, value, handle)</code></pre><h3>Functions</h3><pre><code>static void * rte_lcore_var_lcore (unsigned int lcore_id, void *handle)
__rte_experimental void * rte_lcore_var_alloc (size_t size, size_t align) __rte_alloc_align(2)</code></pre><h2>Detailed Description</h2>
<p>Lcore variables</p>

<p>This API provides a mechanism to create and access per-lcore id variables in a space- and cycle-efficient manner.</p>

<p>Please refer to the lcore variables' programmer's guide for an overview of this API and its implementation.</p>

<p>EXPERIMENTAL: this API may change, or be removed, without prior notice.</p>
<p>Definition in file <b>rte_lcore_var.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_LCORE_VAR_HANDLE_TYPE( type)</h3>
<p><b>Value:</b></p>
<pre>    type *</pre>

<p>Given the lcore variable type, produces the type of the lcore variable handle.</p>
<p>Definition at line <b>37</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_HANDLE( type, name)</h3>
<p><b>Value:</b></p>
<pre>    RTE_LCORE_VAR_HANDLE_TYPE(type) name</pre>

<p>Define an lcore variable handle.</p>

<p>This macro defines a variable which is used as a handle to access the various instances of a per-lcore id variable.</p>

<p>This macro clarifies that the declaration is an lcore handle, not a regular pointer.</p>

<p>Add <b>static</b> as a prefix in case the lcore variable is only to be accessed from a particular translation unit.</p>
<p>Definition at line <b>52</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_ALLOC_SIZE_ALIGN( handle, size, align)</h3>
<p><b>Value:</b></p>
<pre>    handle = rte_lcore_var_alloc(size, align)</pre>

<p>Allocate space for an lcore variable, and initialize its handle.</p>

<p>The values of the lcore variable are initialized to zero.</p>
<p>Definition at line <b>60</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_ALLOC_SIZE( handle, size)</h3>
<p><b>Value:</b></p>
<pre>    RTE_LCORE_VAR_ALLOC_SIZE_ALIGN(handle, size, 0)</pre>

<p>Allocate space for an lcore variable, and initialize its handle, with values aligned for any type of object.</p>

<p>The values of the lcore variable are initialized to zero.</p>
<p>Definition at line <b>69</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_ALLOC( handle)</h3>
<p><b>Value:</b></p>
<pre>    RTE_LCORE_VAR_ALLOC_SIZE_ALIGN(handle, sizeof(*(handle)),   \
                       alignof(typeof(*(handle))))</pre>

<p>Allocate space for an lcore variable of the size and alignment requirements suggested by the handle pointer type, and initialize its handle.</p>

<p>The values of the lcore variable are initialized to zero.</p>
<p>Definition at line <b>78</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_INIT_SIZE_ALIGN( name, size, align)</h3>
<p><b>Value:</b></p>
<pre>    RTE_INIT(rte_lcore_var_init_ ## name)               \
    {                               \
        RTE_LCORE_VAR_ALLOC_SIZE_ALIGN(name, size, align);  \
    }</pre>

<p>Allocate an explicitly-sized, explicitly-aligned lcore variable by means of a <b>RTE_INIT</b> constructor.</p>

<p>The values of the lcore variable are initialized to zero.</p>
<p>Definition at line <b>88</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_INIT_SIZE( name, size)</h3>
<p><b>Value:</b></p>
<pre>    RTE_LCORE_VAR_INIT_SIZE_ALIGN(name, size, 0)</pre>

<p>Allocate an explicitly-sized lcore variable by means of a <b>RTE_INIT</b> constructor.</p>

<p>The values of the lcore variable are initialized to zero.</p>
<p>Definition at line <b>100</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_INIT( name)</h3>
<p><b>Value:</b></p>
<pre>    RTE_INIT(rte_lcore_var_init_ ## name)               \
    {                               \
        RTE_LCORE_VAR_ALLOC(name);              \
    }</pre>

<p>Allocate an lcore variable by means of a <b>RTE_INIT</b> constructor.</p>

<p>The values of the lcore variable are initialized to zero.</p>
<p>Definition at line <b>108</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_LCORE( lcore_id, handle)</h3>
<p><b>Value:</b></p>
<pre>    ((typeof(handle))rte_lcore_var_lcore(lcore_id, handle))</pre>

<p>Get pointer to lcore variable instance with the specified lcore id.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The lcore id specifying which of the RTE_MAX_LCORE value instances should be accessed. The lcore id need not be valid (e.g., may be <b>LCORE_ID_ANY</b>), but in such a case, the pointer is also not valid (and thus should not be dereferenced).
<br/>
<i>handle</i> The lcore variable handle.</p>
<p>Definition at line <b>145</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR( handle)</h3>
<p><b>Value:</b></p>
<pre>    RTE_LCORE_VAR_LCORE(rte_lcore_id(), handle)</pre>

<p>Get pointer to lcore variable instance of the current thread.</p>

<p>May only be used by EAL threads and registered non-EAL threads.</p>
<p>Definition at line <b>153</b> of file <b>rte_lcore_var.h</b>.</p> <h3>#define RTE_LCORE_VAR_FOREACH( lcore_id, value, handle)</h3>
<p><b>Value:</b></p>
<pre>    for ((lcore_id) =                       \
             (((value) = RTE_LCORE_VAR_LCORE(0, handle)), 0); \
         (lcore_id) &lt; RTE_MAX_LCORE;                \
         (lcore_id)++, (value) = RTE_LCORE_VAR_LCORE(lcore_id, \
                                   handle))</pre>

<p>Iterate over each lcore id's value for an lcore variable.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> An unsigned int variable successively set to the lcore id of every valid lcore id (up to RTE_MAX_LCORE).
<br/>
<i>value</i> A pointer variable successively set to point to lcore variable value instance of the current lcore id being processed.
<br/>
<i>handle</i> The lcore variable handle.</p>
<p>Definition at line <b>168</b> of file <b>rte_lcore_var.h</b>.</p> <h2>Function Documentation</h2> <h3>void * rte_lcore_var_lcore (unsigned int lcore_id, void * handle) [inline], [static]</h3>
<p>Get void pointer to lcore variable instance with the specified lcore id.</p>

<p><b>Parameters</b></p>
<p><i>lcore_id</i> The lcore id specifying which of the RTE_MAX_LCORE value instances should be accessed. The lcore id need not be valid (e.g., may be <b>LCORE_ID_ANY</b>), but in such a case, the pointer is also not valid (and thus should not be dereferenced).
<br/>
<i>handle</i> The lcore variable handle.</p>
<p>Definition at line <b>127</b> of file <b>rte_lcore_var.h</b>.</p> <h3>__rte_experimental void * rte_lcore_var_alloc (size_t size, size_t align)</h3>
<p>Allocate space in the per-lcore id buffers for an lcore variable.</p>

<p>The pointer returned is only an opaque identifier of the variable. To get an actual pointer to a particular instance of the variable, use <b>RTE_LCORE_VAR</b> or <b>RTE_LCORE_VAR_LCORE</b>.</p>

<p>The lcore variable values' memory is set to zero.</p>

<p>The allocation is always successful, barring a fatal exhaustion of the per-lcore id buffer space.</p>

<p><b>rte_lcore_var_alloc()</b> is not multi-thread safe.</p>

<p>The allocated memory cannot be freed.</p>

<p><b>Parameters</b></p>
<p><i>size</i> The size (in bytes) of the variable's per-lcore id value. Must be &gt; 0.
<br/>
<i>align</i> If 0, the values will be suitably aligned for any kind of type (i.e., alignof(max_align_t)). Otherwise, the values will be aligned on a multiple of <i>align</i>, which must be a power of 2 and equal or less than RTE_CACHE_LINE_SIZE.</p>
<p><b>Returns</b></p>
<p>The variable's handle, stored in a void pointer value. The value is always non-NULL.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
