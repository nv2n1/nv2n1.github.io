---
title: "xkbfreegeomkeys(3)"
name: "xkbfreegeomkeys"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbfreegeomkeys/"
description: "XkbFreeGeomKeys – Free geometry keys"
---

<p>XkbFreeGeomKeys – Free geometry keys</p> <h2>SYNOPSIS</h2>
<pre><code>void XkbFreeGeomKeys (XkbRowPtr
    row, int first, int
    count, Bool free_all);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>row</i></dt> 
<dd>row in which keys should be freed</dd> 
<dt><i>first</i></dt> 
<dd>first key to be freed</dd> 
<dt><i>count</i></dt> 
<dd>number of keys to be freed</dd> 
<dt><i>free_all</i></dt> 
<dd>True =&gt; all keys are freed</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If <i>free_all</i> is True, all keys are freed regardless of the value of <i>first</i> or <i>count.</i> Otherwise, <i>count</i> keys are freed beginning with the one specified by <i>first.</i></p>
