---
title: "libatomic-ops(3)"
name: "libatomic-ops"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libatomic-ops/"
description: "libatomic-ops – Library providing user level atomic operations"
---

<p>libatomic-ops – Library providing user level atomic operations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atomic_ops.h&gt;</code></pre><p>cc ... -latomic_ops</p><p>Note that all operations have an additional barrier option that can be set explicitly.</p><pre><code>void AO_load(AO_t *addr)
void AO_store(AO_t *addr, AO_t val)
int AO_test_and_set (AO_t *addr)
AO_t AO_fetch_and_add(AO_t *addr, AO_t incr)
AO_t AO_fetch_and_add1(AO_t *addr)
AO_t AO_fetch_and_sub1(AO_t *addr)
void AO_or(AO_t *p, AO_t incr)
int AO_compare_and_swap(AO_t *addr, AO_t old, AO_t new_val)</code></pre><h2>DESCRIPTION</h2>
<p><b>libatomic-ops</b> offers a programming interface to a comprehensive range of atomic operations at user level.</p>
<p>We define various atomic operations on memory in a machine-specific way. Unfortunately, this is complicated by the fact that these may or may not be combined with various memory barriers. Thus the actual operations we define have the form <b>AO_&lt;atomic-op&gt;_&lt;barrier&gt;</b> for all plausible combinations of &lt;atomic-op&gt; and &lt;barrier&gt;.</p>
<p>The valid barrier suffixes are</p>
<dl> 
<dt><b>_release</b></dt> 
<dd>Earlier operations may not be delayed past it.</dd> 
<dt><b>_acquire</b></dt> 
<dd>Later operations may not move ahead of it.</dd> 
<dt><b>_read</b></dt> 
<dd>Subsequent reads must follow this operation and preceding reads.</dd> 
<dt><b>_write</b></dt> 
<dd>Earlier writes precede both this operation and later writes.</dd> 
<dt><b>_full</b></dt> 
<dd>Ordered with respect to both earlier and later memops.</dd> 
<dt><b>_release_write</b></dt> 
<dd>Ordered with respect to earlier writes.</dd> 
<dt><b>_acquire_read</b></dt> 
<dd>Ordered with repsect to later reads.  </dd>
</dl>
<p>This of course results in a mild combinatorial explosion.</p>
<p>The library will find the least expensive way to implement your operations on the applicable hardware. In many cases that will involve, for example, a stronger memory barrier, or a combination of hardware primitives.</p>
<p>Note that atomicity guarantees are valid only if both readers and writers use AO_ operations to access the shared value, while ordering constraints are intended to apply all memory operations. If a location can potentially be accessed simultaneously from multiple threads, and one of those accesses may be a write access, then all such accesses to that location should be through AO_ primitives. However if AO_ operations enforce sufficient ordering to ensure that a location x cannot be accessed concurrently, or can only be read concurrently, then x can be accessed via ordinary references and assignments.</p>
<p>All operations operate on an <b>AO_t</b> value, which is the natural word size for the architecture.</p>
<p><b>AO_load</b> and <b>AO_store</b> load and store the specified pointer address.</p>
<p><b>AO_test_and_set</b> atomically replaces an address with <b>AO_TS_SET</b> and returns the prior value. An <b>AO_TS_t location can be reset with the</b> <b>AO_CLEAR</b> macro, which usually uses <b>AO_store_release</b></p>
<p><b>AO_fetch_and_add</b> takes an address and a value to add.</p>
<p><b>AO_fetch_and_add1</b> and <b>AO_fetch_and_sub1</b> are provided since they may have faster implemenations on some hardware</p>
<p><b>AO_or</b> atomically ors an <i>AO_t</i> value into a memory location, but does not provide access to the original</p>
<p><b>AO_compare_and_swap</b> takes an address, an old value and a new value and returns an int. <i>non-zero</i> indicates the compare and swap succeeded.</p> <h2>SEE ALSO</h2>
<p>libatomic-stack(3), libatomic-malloc(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ian Wienand &lt;ianw@gelato.unsw.edu.au&gt;, based on comments in the source code. It was written for the Debian project (but may be used by others).</p>
