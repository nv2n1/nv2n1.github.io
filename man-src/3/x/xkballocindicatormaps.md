---
title: "xkballocindicatormaps(3)"
name: "xkballocindicatormaps"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkballocindicatormaps/"
description: "XkbAllocIndicatorMaps – Allocates, directly, the indicators member of the keyboard description record"
---

<p>XkbAllocIndicatorMaps – Allocates, directly, the <i>indicators</i> member of the keyboard description record</p> <h2>SYNOPSIS</h2>
<pre><code>Status XkbAllocIndicatorMaps (variable_type
    *xkb);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>xkb</i></dt> 
<dd>keyboard description structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>xkb</i> parameter must point to a valid keyboard description. If it doesn't, <i>XkbAllocIndicatorMaps</i> returns a BadMatch error. Otherwise, <i>XkbAllocIndicatorMaps</i> allocates and initializes the <i>indicators</i> member of the keyboard description record and returns Success. If <i>XkbAllocIndicatorMaps</i> was unable to allocate the indicators record, it reports a BadAlloc error.</p> <h2>RETURN VALUES&quot;</h2>
<dl> 
<dt>Success</dt> 
<dd>The <i>XkbAllocIndicatorMaps</i> function returns Success if it is successful in allocating and initializing the <i>indicators</i> member of the keyboard description record.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadMatch</b></dt> 
<dd>A compatible version of Xkb was not available in the server or an argument has correct type and range, but is otherwise invalid</dd> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd>
</dl>
