---
title: "ZyanList_(3)"
name: "zyanlist_"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zyanlist_/"
description: "ZyanList_"
---

<p>ZyanList_</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;List.h&gt;</code></pre><h3>Public Attributes</h3><p>ZyanAllocator * allocator ZyanUSize size ZyanUSize element_size ZyanMemberProcedure destructor ZyanListNode * head ZyanListNode * tail void * buffer ZyanUSize capacity ZyanListNode * first_unused</p><h2>Detailed Description</h2>
<p>Defines the <b>ZyanList</b><b> struct.</b></p>

<p>All fields in this struct should be considered as &quot;private&quot;. Any changes may lead to unexpected behavior.</p> <h2>Member Data Documentation</h2> <h3><b>ZyanAllocator</b>* ZyanList_::allocator</h3>
<p>The memory allocator.</p> <h3>void* ZyanList_::buffer</h3>
<p>The data buffer.</p>

<p>Only used for instances created by <b>ZyanListInitCustomBuffer</b><b>.</b></p> <h3>ZyanUSize ZyanList_::capacity</h3>
<p>The data buffer capacity (number of bytes).</p>

<p>Only used for instances created by <b>ZyanListInitCustomBuffer</b><b>.</b></p> <h3><b>ZyanMemberProcedure</b> ZyanList_::destructor</h3>
<p>The element destructor callback.</p> <h3>ZyanUSize ZyanList_::element_size</h3>
<p>The size of a single element in bytes.</p> <h3><b>ZyanListNode</b>* ZyanList_::first_unused</h3>
<p>The first unused node.</p>

<p>When removing a node, the first-unused value is updated to point at the removed node and the next node of the removed node will be updated to point at the old first-unused node.</p>

<p>When appending the memory of the first unused-node is recycled to store the new node. The value of the first-unused node is then updated to point at the reused nodes next node.</p>

<p>If the first-unused value is ZYAN_NULL, any new node will be &quot;allocated&quot; behind the tail node (if there is enough space left in the fixed size buffer).</p>

<p>Only used for instances created by <b>ZyanListInitCustomBuffer</b><b>.</b></p> <h3><b>ZyanListNode</b>* ZyanList_::head</h3>
<p>The head node.</p> <h3>ZyanUSize ZyanList_::size</h3>
<p>The current number of elements in the list.</p> <h3><b>ZyanListNode</b>* ZyanList_::tail</h3>
<p>The tail node.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for Zycore from the source code.</p>
