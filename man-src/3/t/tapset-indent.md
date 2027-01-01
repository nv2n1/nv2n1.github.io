---
title: "tapset::indent(3)"
name: "tapset-indent"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-indent/"
description: "tapset::indent – systemtap indent tapset"
---

<p>tapset::indent – systemtap indent tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>thread_indent</b></dt> 
<dd>returns an amount of space with the current task information</dd>
<dd>See <i>function::thread_indent</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>thread_indent_depth</b></dt> 
<dd>returns the nested-depth of the current task</dd>
<dd>See <i>function::thread_indent_depth</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>indent</b></dt> 
<dd>returns an amount of space to indent</dd>
<dd>See <i>function::indent</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>indent_depth</b></dt> 
<dd>returns the global nested-depth</dd>
<dd>See <i>function::indent_depth</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::thread_indent</i>(3stap), <i>function::thread_indent_depth</i>(3stap), <i>function::indent</i>(3stap), <i>function::indent_depth</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
