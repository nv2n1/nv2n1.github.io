---
title: "tapset::guru-signal(3)"
name: "tapset-guru-signal"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-guru-signal/"
description: "tapset::guru-signal – systemtap guru-signal tapset"
---

<p>tapset::guru-signal – systemtap guru-signal tapset</p>
 <h2>DESCRIPTION</h2><p> Functions in the guru-signal tapset allow a probe handler to queue <br/> a user-space signals. Such operations may only be safe from some <br/> kinds of probe points, therefore are guru-mode only.</p>

<dl> 
<dt><b>raise</b></dt> 
<dd>raise a signal in the current thread</dd>
<dd>See <i>function::raise</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::raise</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
