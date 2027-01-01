---
title: "rte_eal_tailq_register(3)"
name: "rte_eal_tailq_register"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eal_tailq_register/"
description: "rte_tailq.h"
---

<p>rte_tailq.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdio.h&gt;
#include &lt;rte_debug.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_tailq_entry struct rte_tailq_head</p><h3>Macros</h3><pre><code>#define RTE_TAILQ_CAST(tailq_entry, struct_name)
#define RTE_TAILQ_LOOKUP(name, struct_name)</code></pre><h3>Functions</h3><pre><code>RTE_TAILQ_HEAD (rte_tailq_entry_head, rte_tailq_entry)
void rte_dump_tailq (FILE *f)
struct rte_tailq_head * rte_eal_tailq_lookup (const char *name)
int rte_eal_tailq_register (struct rte_tailq_elem *t)</code></pre><h2>Detailed Description</h2>
<p>Here defines rte_tailq APIs for only internal use</p>
<p>Definition in file <b>rte_tailq.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TAILQ_CAST( tailq_entry, struct_name)</h3>
<p><b>Value:</b></p>
<pre>    (struct struct_name *)&amp;(tailq_entry)-&gt;tailq_head</pre>

<p>Return the first tailq entry cast to the right struct.</p>
<p>Definition at line <b>56</b> of file <b>rte_tailq.h</b>.</p> <h3>#define RTE_TAILQ_LOOKUP( name, struct_name)</h3>
<p><b>Value:</b></p>
<pre>    __extension__ ({ \
    struct rte_tailq_head *head = rte_eal_tailq_lookup(name); \
    head == NULL ? NULL : RTE_TAILQ_CAST(head, struct_name); \
})</pre>

<p>Utility macro to make looking up a tailqueue for a particular struct easier.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of tailq
<br/>
<i>struct_name</i> The name of the list type we are using. (Generally this is the same as the first parameter passed to TAILQ_HEAD macro)</p>
<p><b>Returns</b></p>
<p>The return value from rte_eal_tailq_lookup, typecast to the appropriate structure pointer type. NULL on error.</p>
<p>Definition at line <b>74</b> of file <b>rte_tailq.h</b>.</p> <h2>Function Documentation</h2> <h3>RTE_TAILQ_HEAD (rte_tailq_entry_head , <b>rte_tailq_entry</b> )</h3>
<p>dummy</p> <h3>void rte_dump_tailq (FILE * f)</h3>
<p>Dump tail queues to a file.</p>

<p><b>Parameters</b></p>
<p><i>f</i> A pointer to a file for output</p> <h3>struct <b>rte_tailq_head</b> * rte_eal_tailq_lookup (const char * name)</h3>
<p>Lookup for a tail queue.</p>

<p>Get a pointer to a tail queue header of a tail queue identified by the name given as an argument. Note: this function is not multi-thread safe, and should only be called from a single thread at a time</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the queue.</p>
<p><b>Returns</b></p>
<p>A pointer to the tail queue head structure.</p> <h3>int rte_eal_tailq_register (struct rte_tailq_elem * t)</h3>
<p>Register a tail queue.</p>

<p>Register a tail queue from shared memory. This function is mainly used by EAL_REGISTER_TAILQ macro which is used to register tailq from the different dpdk libraries. Since this macro is a constructor, the function has no access to dpdk shared memory, so the registered tailq can not be used before call to <b>rte_eal_init()</b> which calls rte_eal_tailqs_init().</p>

<p><b>Parameters</b></p>
<p><i>t</i> The tailq element which contains the name of the tailq you want to create (/retrieve when in secondary process).</p>
<p><b>Returns</b></p>
<p>0 on success or -1 in case of an error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
