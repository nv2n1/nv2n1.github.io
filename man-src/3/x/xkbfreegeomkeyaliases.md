---
title: "xkbfreegeomkeyaliases(3)"
name: "xkbfreegeomkeyaliases"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbfreegeomkeyaliases/"
description: "XkbFreeGeomKeyAliases – Free geometry key aliases"
---

<p>XkbFreeGeomKeyAliases – Free geometry key aliases</p> <h2>SYNOPSIS</h2>
<pre><code>void XkbFreeGeomKeyAliases (XkbGeometryPtr
    geom, int first, int
    count, Bool free_all);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>geom</i></dt> 
<dd>geometry in which key aliases should be freed</dd> 
<dt><i>first</i></dt> 
<dd>first key alias to be freed</dd> 
<dt><i>count</i></dt> 
<dd>number of key aliases to be freed</dd> 
<dt><i>free_all</i></dt> 
<dd>True =&gt; all key aliases are freed</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xkb provides a number of functions to allocate and free subcomponents of a keyboard geometry. Use these functions to create or modify keyboard geometries. Note that these functions merely allocate space for the new element(s), and it is up to you to fill in the values explicitly in your code. These allocation functions increase <i>sz_*</i> but never touch <i>num_*</i> (unless there is an allocation failure, in which case they reset both <i>sz_*</i> and <i>num_*</i> to zero). These functions return Success if they succeed, BadAlloc if they are not able to allocate space, or BadValue if a parameter is not as expected.</p>
<p>If <i>free_all</i> is True, all aliases in the top level of the specified geometry <i>geom</i> are freed regardless of the value of <i>first</i> or <i>count.</i> Otherwise, <i>count</i> aliases in <i>geom</i> are freed beginning with the one specified by <i>first.</i></p> <h2>RETURN VALUES</h2>
<dl> 
<dt>Success</dt> 
<dd>The XkbFreeGeomKeyAliases function returns Success if there are no allocation errors.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>Unable to allocate storage</dd> 
<dt><b>BadValue</b></dt> 
<dd>An argument is out of range</dd>
</dl>
