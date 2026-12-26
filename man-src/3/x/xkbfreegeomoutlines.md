---
title: "xkbfreegeomoutlines(3)"
name: "xkbfreegeomoutlines"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbfreegeomoutlines/"
description: "XkbFreeGeomOutlines – Free geometry outlines"
---

<p>XkbFreeGeomOutlines – Free geometry outlines</p> <h2>SYNOPSIS</h2>
<pre><code>void XkbFreeGeomOutlines (XkbShapePtr
    shape, int first, int
    count, Bool free_all);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>shape</i></dt> 
<dd>shape in which outlines should be freed</dd> 
<dt><i>first</i></dt> 
<dd>first outline to be freed</dd> 
<dt><i>count</i></dt> 
<dd>number of outlines to be freed</dd> 
<dt><i>free_all</i></dt> 
<dd>True =&gt; all outlines are freed</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If <i>free_all</i> is True, all outlines are freed regardless of the value of <i>first</i> or <i>count.</i> Otherwise, <i>count</i> outlines are freed beginning with the one specified by <i>first.</i></p>
