---
title: "tapset::errno(3)"
name: "tapset-errno"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-errno/"
description: "tapset::errno – systemtap errno tapset"
---

<p>tapset::errno – systemtap errno tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>errno_str</b></dt> 
<dd>Symbolic string associated with error code</dd>
<dd>See <i>function::errno_str</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>returnval</b></dt> 
<dd>Possible return value of probed function</dd>
<dd>See <i>function::returnval</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>returnstr</b></dt> 
<dd>Formats the return value as a string</dd>
<dd>See <i>function::returnstr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>return_str</b></dt> 
<dd>Formats the return value as a string</dd>
<dd>See <i>function::return_str</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::errno_str</i>(3stap), <i>function::returnval</i>(3stap), <i>function::returnstr</i>(3stap), <i>function::return_str</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
