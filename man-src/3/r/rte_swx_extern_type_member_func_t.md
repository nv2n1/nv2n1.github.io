---
title: "rte_swx_extern_type_member_func_t(3)"
name: "rte_swx_extern_type_member_func_t"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_extern_type_member_func_t/"
description: "rte_swx_extern.h"
---

<p>rte_swx_extern.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Typedefs</h3><pre><code>typedef void *(* rte_swx_extern_type_constructor_t) (const char *args)
typedef void(* rte_swx_extern_type_destructor_t) (void *object)
typedef int(* rte_swx_extern_type_member_func_t) (void *object, void *mailbox)
typedef int(* rte_swx_extern_func_t) (void *mailbox)</code></pre><h2>Detailed Description</h2>
<p>RTE SWX Extern objects and functions</p>

<p>Extern object and extern function interfaces. The extern objects and extern functions provide the mechanisms to hook external functionality into the packet processing pipeline.</p>
<p>Definition in file <b>rte_swx_extern.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void *(* rte_swx_extern_type_constructor_t) (const char *args)</h3>
<p>Extern object constructor</p>

<p><b>Parameters</b></p>
<p><i>args</i> Extern object constructor arguments. It may be NULL.</p>
<p><b>Returns</b></p>
<p>Extern object handle.</p>
<p>Definition at line <b>30</b> of file <b>rte_swx_extern.h</b>.</p> <h3><b>typedef</b> void(* rte_swx_extern_type_destructor_t) (void *object)</h3>
<p>Extern object destructor</p>

<p><b>Parameters</b></p>
<p><i>object</i> Extern object handle.</p>
<p>Definition at line <b>39</b> of file <b>rte_swx_extern.h</b>.</p> <h3><b>typedef</b> int(* rte_swx_extern_type_member_func_t) (void *object, void *mailbox)</h3>
<p>Extern object member function</p>

<p>The mailbox is used to pass input arguments to the member function and retrieve the output results. The mailbox mechanism allows for multiple concurrent executions of the same member function for the same extern object.</p>

<p>Multiple invocations of the same member function may be required in order for the associated operation to complete. The completion is flagged by a return value of 1, in which case the results are available in the mailbox; in case of a return value of 0, the operation is not yet completed, so the member function must be invoked again with exactly the same object and mailbox arguments.</p>

<p><b>Parameters</b></p>
<p><i>object</i> Extern object handle.
<br/>
<i>mailbox</i> Extern object mailbox.</p>
<p><b>Returns</b></p>
<p>0 when the operation is not yet completed, and 1 when the operation is completed. No other return values are allowed.</p>
<p>Definition at line <b>64</b> of file <b>rte_swx_extern.h</b>.</p> <h3><b>typedef</b> int(* rte_swx_extern_func_t) (void *mailbox)</h3>
<p>The mailbox is used to pass input arguments to the extern function and retrieve the output results. The mailbox mechanism allows for multiple concurrent executions of the same extern function.</p>

<p>Multiple invocations of the same extern function may be required in order for the associated operation to complete. The completion is flagged by a return value of 1, in which case the results are available in the mailbox; in case of a return value of 0, the operation is not yet completed, so the extern function must be invoked again with exactly the same mailbox argument.</p>

<p><b>Parameters</b></p>
<p><i>mailbox</i> Extern object mailbox.</p>
<p><b>Returns</b></p>
<p>0 when the operation is not yet completed, and 1 when the operation is completed. No other return values are allowed.</p>
<p>Definition at line <b>87</b> of file <b>rte_swx_extern.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
