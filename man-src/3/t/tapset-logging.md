---
title: "tapset::logging(3)"
name: "tapset-logging"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-logging/"
description: "tapset::logging – systemtap logging tapset"
---

<p>tapset::logging – systemtap logging tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>log</b></dt> 
<dd>Send a line to the common trace buffer</dd>
<dd>See <i>function::log</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>warn</b></dt> 
<dd>Send a line to the warning stream</dd>
<dd>See <i>function::warn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>exit</b></dt> 
<dd>Start shutting down probing script.</dd>
<dd>See <i>function::exit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>abort</b></dt> 
<dd>Immediately shutting down probing script.</dd>
<dd>See <i>function::abort</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>error</b></dt> 
<dd>Send an error message</dd>
<dd>See <i>function::error</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>assert</b></dt> 
<dd>evaluate assertion</dd>
<dd>See <i>function::assert</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>assert</b></dt> 
<dd>evaluate assertion</dd>
<dd>See <i>function::assert</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ftrace</b></dt> 
<dd>Send a message to the ftrace ring-buffer</dd>
<dd>See <i>function::ftrace</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>printk</b></dt> 
<dd>Send a message to the kernel trace buffer</dd>
<dd>See <i>function::printk</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>dump_stack</b></dt> 
<dd>Send the kernel backtrace to the kernel trace buffer</dd>
<dd>See <i>function::dump_stack</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::log</i>(3stap), <i>function::warn</i>(3stap), <i>function::exit</i>(3stap), <i>function::abort</i>(3stap), <i>function::error</i>(3stap), <i>function::assert</i>(3stap), <i>function::ftrace</i>(3stap), <i>function::printk</i>(3stap), <i>function::dump_stack</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
