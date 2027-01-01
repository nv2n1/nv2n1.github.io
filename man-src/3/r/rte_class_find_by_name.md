---
title: "rte_class_find_by_name(3)"
name: "rte_class_find_by_name"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_class_find_by_name/"
description: "rte_class.h"
---

<p>rte_class.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dev.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_class</p><h3>Macros</h3><pre><code>#define RTE_REGISTER_CLASS(nm, cls)</code></pre><h3>Typedefs</h3><pre><code>typedef int(* rte_class_cmp_t) (const struct rte_class *cls, const void *data)</code></pre><h3>Functions</h3><pre><code>RTE_TAILQ_HEAD (rte_class_list, rte_class)
struct rte_class * rte_class_find (const struct rte_class *start, rte_class_cmp_t cmp, const void *data)
struct rte_class * rte_class_find_by_name (const char *name)
void rte_class_register (struct rte_class *cls)
void rte_class_unregister (struct rte_class *cls)</code></pre><h2>Detailed Description</h2>
<p>DPDK device class interface.</p>

<p>This file describes the interface of the device class abstraction layer.</p>

<p>A device class defines the type of function a device will be used for e.g.: Ethernet adapter (eth), cryptographic co-processor (crypto), etc.</p>
<p>Definition in file <b>rte_class.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_REGISTER_CLASS( nm, cls)</h3>
<p><b>Value:</b></p>
<pre>RTE_INIT_PRIO(classinitfn_ ##nm, CLASS) \
{\
    (cls).name = RTE_STR(nm); \
    rte_class_register(&amp;cls); \
}</pre>

<p>Helper for Class registration. The constructor has lower priority than Bus constructors. The constructor has higher priority than PMD constructors.</p>
<p>Definition at line <b>111</b> of file <b>rte_class.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> int(* rte_class_cmp_t) (const struct <b>rte_class</b> *cls, const void *data)</h3>
<p>Class comparison function.</p>

<p><b>Parameters</b></p>
<p><i>cls</i> Class under test.
<br/>
<i>data</i> Data to compare against.</p>
<p><b>Returns</b></p>
<p>0 if the class matches the data. !0 if the class does not match. &lt;0 if ordering is possible and the class is lower than the data. &gt;0 if ordering is possible and the class is greater than the data.</p>
<p>Definition at line <b>54</b> of file <b>rte_class.h</b>.</p> <h2>Function Documentation</h2> <h3>RTE_TAILQ_HEAD (rte_class_list , <b>rte_class</b> )</h3>
<p>Double linked list of classes</p> <h3>struct <b>rte_class</b> * rte_class_find (const struct <b>rte_class</b> * start, <b>rte_class_cmp_t</b> cmp, const void * data)</h3>
<p>Class iterator to find a particular class.</p>

<p>This function compares each registered class to find one that matches the data passed as parameter.</p>

<p>If the comparison function returns zero this function will stop iterating over any more classes. To continue a search the class of a previous search can be passed via the start parameter.</p>

<p><b>Parameters</b></p>
<p><i>start</i> Starting point for the iteration.
<br/>
<i>cmp</i> Comparison function.
<br/>
<i>data</i> Data to pass to comparison function.</p>
<p><b>Returns</b></p>
<p>A pointer to a <b>rte_class</b> structure or NULL in case no class matches</p> <h3>struct <b>rte_class</b> * rte_class_find_by_name (const char * name)</h3>
<p>Find the registered class for a given name.</p> <h3>void rte_class_register (struct <b>rte_class</b> * cls)</h3>
<p>Register a Class handle.</p>

<p><b>Parameters</b></p>
<p><i>cls</i> A pointer to a <b>rte_class</b> structure describing the class to be registered.</p> <h3>void rte_class_unregister (struct <b>rte_class</b> * cls)</h3>
<p>Unregister a Class handle.</p>

<p><b>Parameters</b></p>
<p><i>cls</i> A pointer to a <b>rte_class</b> structure describing the class to be unregistered.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
