---
title: "rtapi_atomic(3)"
name: "rtapi_atomic"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_atomic/"
description: "rtapi_atomic – subset of C11 <stdatomic.h>"
---

<p>rtapi_atomic – subset of C11 &lt;stdatomic.h&gt;</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_atomic.h&gt;</p>
<p>enum memory_order { ... };</p>
<p>#define atomic_store(obj, desired)...</p>
<p>#define atomic_store_explicit(obj, desired, order)...</p>
<p>#define atomic_load(obj)...</p>
<p>#define atomic_load_explicit(obj, order)...</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><b>volatile A*</b> <i>obj</i></dt> 
<dd>A pointer to a volatile object that is the destination of the store or the source of the load. The pointer must have an appropriate type and alignment such that the underlying store or load operation itself is atomic; at a minimum, a properly aligned &quot;int&quot; may be assumed to be such a type. Improper size or alignment are undiagnosed errors.</dd> 
<dt><b>C</b> <i>desired</i></dt> 
<dd>The value to be stored in the object. &quot;*obj = desired&quot; must be well-formed.</dd> 
<dt><b>memory_order</b> order</dt> 
<dd>The required memory ordering semantic.  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>This header provides at least the subset of C11's &lt;stdatomic.h&gt; given above. When there is an ordering requirement for multiple values read or written in RTAPI shared memory areas by other threads of execution, including the values of HAL pins and parameters, these functions (or function-like macros) are the only way to ensure the ordering requirement is obeyed. Otherwise, according to architecture-specific rules, loads and stores may be reordered from their normal source code order.</p>
<p>For example, to leave a message in a shared memory area from one thread and retrieve it from another, the writer must use an atomic store for the &quot;message is complete&quot; variable, and the reader must use an atomic load when checking that variable:</p>
 <pre>// producer
*message = 42;
atomic_store_explicit(message_ready, 1, memory_order_release);
// consumer
while(atomic_load_explicit(message_ready, memory_order_acquire) == 0) sched_yield();
printf(&quot;message was %d\n&quot;, *message); // must print 42
</pre>  <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from any code.</p> <h2>RETURN VALUE</h2>
<p><b>atomic_load</b> and <b>atomic_load_explicit</b> return the value pointed to by the <i>obj</i> argument.</p>
<p><b>atomic_store</b> and <b>atomic_store_explicit</b> have no return value.</p>
 <h2>SEE ALSO</h2>
<p><b>&lt;stdatomic.h&gt;</b> (C11), <b>&lt;rtapi_bitops.h&gt;</b> (for other atomic memory operations supported by rtapi)</p>
