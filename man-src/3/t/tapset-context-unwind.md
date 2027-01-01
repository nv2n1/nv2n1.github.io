---
title: "tapset::context-unwind(3)"
name: "tapset-context-unwind"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-context-unwind/"
description: "tapset::context-unwind – systemtap context-unwind tapset"
---

<p>tapset::context-unwind – systemtap context-unwind tapset</p>
 <h2>DESCRIPTION</h2><p> Context functions provide additional information about where an event occurred. These functions can provide information such as a backtrace to where the event occurred and the current register values for the processor.</p>

<dl> 
<dt><b>print_backtrace</b></dt> 
<dd>Print kernel stack back trace</dd>
<dd>See <i>function::print_backtrace</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>print_backtrace_fileline</b></dt> 
<dd>Print kernel stack back trace</dd>
<dd>See <i>function::print_backtrace_fileline</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sprint_backtrace</b></dt> 
<dd>Return stack back trace as string</dd>
<dd>See <i>function::sprint_backtrace</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>backtrace</b></dt> 
<dd>Hex backtrace of current kernel stack</dd>
<dd>See <i>function::backtrace</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>task_backtrace</b></dt> 
<dd>Hex backtrace of an arbitrary task</dd>
<dd>See <i>function::task_backtrace</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::print_backtrace</i>(3stap), <i>function::print_backtrace_fileline</i>(3stap), <i>function::sprint_backtrace</i>(3stap), <i>function::backtrace</i>(3stap), <i>function::task_backtrace</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
