---
title: "rte_stack_free_count(3)"
name: "rte_stack_free_count"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_stack_free_count/"
description: "rte_stack.h"
---

<p>rte_stack.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdalign.h&gt;
#include &lt;rte_debug.h&gt;
#include &lt;rte_errno.h&gt;
#include &lt;rte_memzone.h&gt;
#include &lt;rte_spinlock.h&gt;
#include 'rte_stack_std.h'
#include 'rte_stack_lf.h'</code></pre><h3>Macros</h3><pre><code>#define RTE_STACK_NAMESIZE
#define RTE_STACK_F_LF 0x0001</code></pre><h3>Functions</h3><pre><code>struct __rte_aligned (16) rte_stack_lf_head
static __rte_always_inline unsigned int rte_stack_push (struct rte_stack *s, void *const *obj_table, unsigned int n)
static __rte_always_inline unsigned int rte_stack_pop (struct rte_stack *s, void **obj_table, unsigned int n)
static __rte_always_inline unsigned int rte_stack_count (struct rte_stack *s)
static __rte_always_inline unsigned int rte_stack_free_count (struct rte_stack *s)
struct rte_stack * rte_stack_create (const char *name, unsigned int count, int socket_id, uint32_t flags)
void rte_stack_free (struct rte_stack *s)
struct rte_stack * rte_stack_lookup (const char *name)</code></pre><h2>Detailed Description</h2>
<p>RTE Stack.</p>

<p>librte_stack provides an API for configuration and use of a bounded stack of pointers. Push and pop operations are MT-safe, allowing concurrent access, and the interface supports pushing and popping multiple pointers at a time.</p>
<p>Definition in file <b>rte_stack.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_STACK_NAMESIZE</h3>
<p><b>Value:</b></p>
<pre>               (RTE_MEMZONE_NAMESIZE - \
               sizeof(RTE_STACK_MZ_PREFIX) + 1)</pre>

<p>The maximum length of a stack name.</p>
<p>Definition at line <b>28</b> of file <b>rte_stack.h</b>.</p> <h3>#define RTE_STACK_F_LF 0x0001</h3>
<p>The stack uses lock-free push and pop functions. This flag is only supported on x86_64 or arm64 platforms, currently.</p>
<p>Definition at line <b>89</b> of file <b>rte_stack.h</b>.</p> <h2>Function Documentation</h2> <h3>struct __rte_aligned (16 )</h3>
<p>&lt; Stack top</p>

<p>&lt; Modification counter for avoiding ABA problem</p>
<p>Definition at line <b>1</b> of file <b>rte_stack.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_stack_push (struct rte_stack * s, void *const * obj_table, unsigned int n) [static]</h3>
<p>Push several objects on the stack (MT-safe).</p>

<p><b>Parameters</b></p>
<p><i>s</i> A pointer to the stack structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to push on the stack from the obj_table.</p>
<p><b>Returns</b></p>
<p>Actual number of objects pushed (either 0 or <i>n</i>).</p>
<p>Definition at line <b>111</b> of file <b>rte_stack.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_stack_pop (struct rte_stack * s, void ** obj_table, unsigned int n) [static]</h3>
<p>Pop several objects from the stack (MT-safe).</p>

<p><b>Parameters</b></p>
<p><i>s</i> A pointer to the stack structure.
<br/>
<i>obj_table</i> A pointer to a table of void * pointers (objects).
<br/>
<i>n</i> The number of objects to pull from the stack.</p>
<p><b>Returns</b></p>
<p>Actual number of objects popped (either 0 or <i>n</i>).</p>
<p>Definition at line <b>135</b> of file <b>rte_stack.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_stack_count (struct rte_stack * s) [static]</h3>
<p>Return the number of used entries in a stack.</p>

<p><b>Parameters</b></p>
<p><i>s</i> A pointer to the stack structure.</p>
<p><b>Returns</b></p>
<p>The number of used entries in the stack.</p>
<p>Definition at line <b>155</b> of file <b>rte_stack.h</b>.</p> <h3><b>__rte_always_inline</b> unsigned int rte_stack_free_count (struct rte_stack * s) [static]</h3>
<p>Return the number of free entries in a stack.</p>

<p><b>Parameters</b></p>
<p><i>s</i> A pointer to the stack structure.</p>
<p><b>Returns</b></p>
<p>The number of free entries in the stack.</p>
<p>Definition at line <b>174</b> of file <b>rte_stack.h</b>.</p> <h3>struct rte_stack * rte_stack_create (const char * name, unsigned int count, int socket_id, uint32_t flags)</h3>
<p>Create a new stack named <i>name</i> in memory.</p>

<p>This function uses memzone_reserve() to allocate memory for a stack of size <i>count</i>. The behavior of the stack is controlled by the <i>flags</i>.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the stack.
<br/>
<i>count</i> The size of the stack.
<br/>
<i>socket_id</i> The <i>socket_id</i> argument is the socket identifier in case of NUMA. The value can be <i>SOCKET_ID_ANY</i> if there is no NUMA constraint for the reserved zone.
<br/>
<i>flags</i> An OR of the following:</p><dl> 
<dt>•</dt> 
<dd>RTE_STACK_F_LF: If this flag is set, the stack uses lock-free variants of the push and pop functions. Otherwise, it achieves thread-safety using a lock.</dd>
</dl> <p><b>Returns</b></p>
<p>On success, the pointer to the new allocated stack. NULL on error with rte_errno set appropriately. Possible errno values include:</p><ul> <li>ENOSPC - the maximum number of memzones has already been allocated</li> <li>EEXIST - a stack with the same name already exists</li> <li>ENOMEM - insufficient memory to create the stack</li> <li>ENAMETOOLONG - name size exceeds RTE_STACK_NAMESIZE</li> <li>ENOTSUP - platform does not support given flags combination.</li>
</ul> <h3>void rte_stack_free (struct rte_stack * s)</h3>
<p>Free all memory used by the stack.</p>

<p><b>Parameters</b></p>
<p><i>s</i> Pointer to stack created with <b>rte_stack_create()</b>. If s is NULL, no operation is performed.</p> <h3>struct rte_stack * rte_stack_lookup (const char * name)</h3>
<p>Lookup a stack by its name.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name of the stack.</p>
<p><b>Returns</b></p>
<p>The pointer to the stack matching the name, or NULL if not found, with rte_errno set appropriately. Possible rte_errno values include:</p><ul> <li>ENOENT - Stack with name <i>name</i> not found.</li> <li>EINVAL - <i>name</i> pointer is NULL.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
