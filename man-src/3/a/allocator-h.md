---
title: "Allocator.h(3)"
name: "allocator-h"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allocator-h/"
description: "include/Zycore/Allocator.h"
---

<p>include/Zycore/Allocator.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Zycore/Status.h&gt;
#include &lt;Zycore/Types.h&gt;</code></pre><h3>Classes</h3><p>struct ZyanAllocator_</p><h3>Typedefs</h3><pre><code>typedef ZyanStatus(* ZyanAllocatorAllocate) (struct ZyanAllocator_ *allocator, void **p, ZyanUSize element_size, ZyanUSize n)
typedef ZyanStatus(* ZyanAllocatorDeallocate) (struct ZyanAllocator_ *allocator, void *p, ZyanUSize element_size, ZyanUSize n)
typedef struct ZyanAllocator_ ZyanAllocator</code></pre><h3>Functions</h3><pre><code>ZYCORE_EXPORT ZyanStatus ZyanAllocatorInit (ZyanAllocator *allocator, ZyanAllocatorAllocate allocate, ZyanAllocatorAllocate reallocate, ZyanAllocatorDeallocate deallocate)
ZYCORE_EXPORT ZYAN_REQUIRES_LIBC ZyanAllocator * ZyanAllocatorDefault (void)</code></pre><h2>Typedef Documentation</h2> <h3>typedef struct <b>ZyanAllocator_</b> <b>ZyanAllocator</b></h3>
<p>Defines the <b>ZyanAllocator</b><b> struct.</b></p>

<p>This is the base class for all custom allocator implementations.</p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h3>typedef <b>ZyanStatus</b>(* ZyanAllocatorAllocate) (struct <b>ZyanAllocator_</b> *allocator, void **p, ZyanUSize element_size, ZyanUSize n)</h3>
<p>Defines the <b>ZyanAllocatorAllocate</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>allocator</i> A pointer to the <b>ZyanAllocator</b><b> instance.</b>
<br/>
<i>p</i> Receives a pointer to the first memory block sufficient to hold an array of n elements with a size of element_size.
<br/>
<i>element_size</i> The size of a single element.
<br/>
<i>n</i> The number of elements to allocate storage for.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p>
<p>This prototype is used for the allocate() and reallocate() functions.</p>

<p>The result of the reallocate() function is undefined, if p does not point to a memory block previously obtained by (re-)allocate().</p> <h3>typedef <b>ZyanStatus</b>(* ZyanAllocatorDeallocate) (struct <b>ZyanAllocator_</b> *allocator, void *p, ZyanUSize element_size, ZyanUSize n)</h3>
<p>Defines the <b>ZyanAllocatorDeallocate</b><b> function prototype.</b></p>

<p><b>Parameters</b></p>
<p><i>allocator</i> A pointer to the <b>ZyanAllocator</b><b> instance.</b>
<br/>
<i>p</i> The pointer obtained from (re-)allocate().
<br/>
<i>element_size</i> The size of a single element.
<br/>
<i>n</i> The number of elements earlier passed to (re-)allocate().</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h2>Function Documentation</h2> <h3><b>ZYCORE_EXPORT</b> <b>ZYAN_REQUIRES_LIBC</b> <b>ZyanAllocator</b> * ZyanAllocatorDefault (void )</h3>
<p>Returns the default <b>ZyanAllocator</b><b> instance.</b></p>

<p><b>Returns</b></p>
<p>A pointer to the default <b>ZyanAllocator</b><b> instance.</b></p>
<p>The default allocator uses the default memory manager to allocate memory on the heap.</p>

<p>You should in no case modify the returned allocator instance to avoid unexpected behavior.</p> <h3><b>ZYCORE_EXPORT</b> <b>ZyanStatus</b> ZyanAllocatorInit (<b>ZyanAllocator</b> * allocator, <b>ZyanAllocatorAllocate</b> allocate, <b>ZyanAllocatorAllocate</b> reallocate, <b>ZyanAllocatorDeallocate</b> deallocate)</h3>
<p>Initializes the given <b>ZyanAllocator</b><b> instance.</b></p>

<p><b>Parameters</b></p>
<p><i>allocator</i> A pointer to the <b>ZyanAllocator</b><b> instance.</b>
<br/>
<i>allocate</i> The allocate function.
<br/>
<i>reallocate</i> The reallocate function.
<br/>
<i>deallocate</i> The deallocate function.</p>
<p><b>Returns</b></p>
<p>A zyan status code.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
