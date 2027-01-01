---
title: "libatomic-stack(3)"
name: "libatomic-stack"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libatomic-stack/"
description: "libatomic-stack – Library providing linked stack abstraction"
---

<p>libatomic-stack – Library providing linked stack abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atomic_ops_stack.h&gt;</code></pre><p>cc ... -latomic_ops_gpl</p><p>Note that the AO_stack implementation is licensed under the GPL, unlike the lower level routines.</p><pre><code>void AO_stack_init(AO_stack_t *list);
void AO_stack_push_release(AO_stack_t *list, AO_t *new_element);
AO_t * AO_stack_pop_acquire(volatile AO_stack_t *list);</code></pre><h2>DESCRIPTION</h2>
<p><b>libatomic-stack</b> defines a linked stack abstraction. Stacks may be accessed by multiple concurrent threads. The implementation is 1-lock-free, i.e. it will continue to make progress if at most one thread becomes inactive while operating on the data structure.</p>
<p>This makes it safe to access these data structures from non-reentrant signal handlers, provided at most one non-signal-handler thread is accessing the data structure at once. This latter condition can be ensured by acquiring an ordinary lock around the non-hndler accesses to the data structure.</p>
<p>We use a fully lock-free implementation when the underlying hardware makes that less expensive, i.e. when we have a double-wide compare-and-swap operation available. (The fully lock-free implementation uses an AO_t- sized version count, and assumes it does not wrap during the time any given operation is active. This seems reasonably safe on 32-bit hardware, and very safe on 64-bit hardware.) If a fully lock-free implementation is used, the macro <i>AO_STACK_IS_LOCK_FREE</i> will be defined.</p>
<p>The cleanest way to use these routines is probably to define the stack node type with an initial <i>AO_t</i> link field, so that the conversion between the link-field pointer and the stack element pointer is just a compile-time cast. But other possibilities exist. (This would be cleaner in C++ with templates.)</p>
<p>A stack is represented by an AO_stack_t structure. (This is normally 2 or 3 times the size of a pointer.) It may be statically initialized by setting it to <i>AO_STACK_INITIALIZER</i> , or dynamically initialized to an empty stack with <i>AO_stack_init</i> . There are only three operations for accessing stacks:</p>

<dl> 
<dt><b>AO_stack_init</b></dt> 
<dd>Initalise a stack</dd> 
<dt><b>AO_stack_push_release</b></dt> 
<dd>Push new element onto the stack.</dd> 
<dt><b>AO_stack_pop_acquire</b></dt> 
<dd>Pop element off the stack.  </dd>
</dl>
<p>We require that the objects pushed as list elements remain addressable as long as any push or pop operation are in progress. (It is OK for an object to be &quot;pop&quot;ped off a stack and &quot;deallocated&quot; with a concurrent &quot;pop&quot; on the same stack still in progress, but only if &quot;deallocation&quot; leaves the object addressable. The second &quot;pop&quot; may still read the object, but the value it reads will not matter.)</p>
<p>We require that the headers ( <i>AO_stack</i> objects) remain allocated and valid as long as any operations on them are still in-flight.</p>
<p>We also provide macros <i>AO_REAL_HEAD_PTR</i> that converts an <i>AO_stack_t</i> to a pointer to the link field in the next element, and <i>AO_REAL_NEXT_PTR</i> that converts a link field to a real, dereferencable, pointer to the link field in the next element. This is intended only for debugging, or to traverse the list after modification has ceased. There is otherwise no guarantee that walking a stack using this macro will produce any kind of consistent picture of the data structure.</p> <h2>SEE ALSO</h2>
<p>libatomic-ops(3), libatomic-malloc(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ian Wienand &lt;ianw@gelato.unsw.edu.au&gt;, based on comments in the source code. It was written for the Debian project (but may be used by others).</p>
