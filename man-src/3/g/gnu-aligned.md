---
title: "gnu::aligned(3)"
name: "gnu-aligned"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gnu-aligned/"
description: "gnu::aligned – set alignment of an object"
---

<p>gnu::aligned – set alignment of an object</p> <h2>SYNOPSIS</h2>
<pre><code>[[gnu::aligned(alignment)]]
[[gnu::aligned]]</code></pre><h2>DESCRIPTION</h2>
<p>This attribute can be applied to a type or a variable, and sets its <i>alignment</i> in bytes.</p>
<p>If the <i>alignment</i> is not specified, the maximum alignment is used. This is equivalent to</p>

<pre>[[gnu::aligned(alignof(max_align_t))]]
</pre><h2>VERSIONS</h2>
<dl> 
<dt><b>__attribute__((aligned(</b><i>alignment</i><b>)))</b></dt> 
 
<dt><b>__declspec(align(</b><i>alignment</i><b>))</b></dt> 

</dl>
<p>C11 provides the <b>_Alignas</b>() type specifier, which has similar semantics.</p> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>gcc, g++, clang 11, clang++ 2.8.0.</p> <h2>CAVEATS</h2>
<p>This attribute can increase the natural alignment of a type, but it can't decrease it.</p>
<p>The linker may limit the maximum alignment that can be applied.</p>
