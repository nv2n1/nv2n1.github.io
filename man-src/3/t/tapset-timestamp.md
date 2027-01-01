---
title: "tapset::timestamp(3)"
name: "tapset-timestamp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-timestamp/"
description: "tapset::timestamp – systemtap timestamp tapset"
---

<p>tapset::timestamp – systemtap timestamp tapset</p>
 <h2>DESCRIPTION</h2><p> Each timestamp function returns a value to indicate when a function is executed. These returned values can then be used to indicate when an event occurred, provide an ordering for events, or compute the amount of time elapsed between two time stamps.</p>

<dl> 
<dt><b>get_cycles</b></dt> 
<dd>Processor cycle count</dd>
<dd>See <i>function::get_cycles</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>jiffies</b></dt> 
<dd>Kernel jiffies count</dd>
<dd>See <i>function::jiffies</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>HZ</b></dt> 
<dd>Kernel HZ</dd>
<dd>See <i>function::HZ</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::get_cycles</i>(3stap), <i>function::jiffies</i>(3stap), <i>function::HZ</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
