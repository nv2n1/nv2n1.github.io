---
title: "ZyanVector_(3)"
name: "zyanvector_"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zyanvector_/"
description: "ZyanVector_"
---

<p>ZyanVector_</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Vector.h&gt;</code></pre><h3>Public Attributes</h3><p>ZyanAllocator * allocator ZyanU8 growth_factor ZyanU8 shrink_threshold ZyanUSize size ZyanUSize capacity ZyanUSize element_size ZyanMemberProcedure destructor void * data</p><h2>Detailed Description</h2>
<p>Defines the <b>ZyanVector</b><b> struct.</b></p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h2>Member Data Documentation</h2> <h3><b>ZyanAllocator</b>* ZyanVector_::allocator</h3>
<p>The memory allocator.</p> <h3>ZyanUSize ZyanVector_::capacity</h3>
<p>The maximum capacity (number of elements).</p> <h3>void* ZyanVector_::data</h3>
<p>The data pointer.</p> <h3><b>ZyanMemberProcedure</b> ZyanVector_::destructor</h3>
<p>The element destructor callback.</p> <h3>ZyanUSize ZyanVector_::element_size</h3>
<p>The size of a single element in bytes.</p> <h3>ZyanU8 ZyanVector_::growth_factor</h3>
<p>The growth factor.</p> <h3>ZyanU8 ZyanVector_::shrink_threshold</h3>
<p>The shrink threshold.</p> <h3>ZyanUSize ZyanVector_::size</h3>
<p>The current number of elements in the vector.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
