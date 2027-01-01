---
title: "tapset::guru-delay(3)"
name: "tapset-guru-delay"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-guru-delay/"
description: "tapset::guru-delay – systemtap guru-delay tapset"
---

<p>tapset::guru-delay – systemtap guru-delay tapset</p>
 <h2>DESCRIPTION</h2><p> Functions in the guru-delay tapset allow a probe handler to insert <br/> deliberate delays. This is sometimes useful as a fault-injection <br/> aid. Due to its likelihood of interference with the kernel, guru <br/> mode is required, and overload-prevention is suppressed.</p>

<dl> 
<dt><b>mdelay</b></dt> 
<dd>millisecond delay</dd>
<dd>See <i>function::mdelay</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>udelay</b></dt> 
<dd>microsecond delay</dd>
<dd>See <i>function::udelay</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::mdelay</i>(3stap), <i>function::udelay</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
