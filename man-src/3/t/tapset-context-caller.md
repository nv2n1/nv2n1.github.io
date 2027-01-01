---
title: "tapset::context-caller(3)"
name: "tapset-context-caller"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-context-caller/"
description: "tapset::context-caller – systemtap context-caller tapset"
---

<p>tapset::context-caller – systemtap context-caller tapset</p>
 <h2>DESCRIPTION</h2><p> Provides caller and caller_addr function for context for kernel and user <br/> space.</p>

<dl> 
<dt><b>callers</b></dt> 
<dd>Return first n elements of kernel stack backtrace</dd>
<dd>See <i>function::callers</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>caller</b></dt> 
<dd>Return name and address of calling function</dd>
<dd>See <i>function::caller</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>caller_addr</b></dt> 
<dd>Return caller address</dd>
<dd>See <i>function::caller_addr</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::callers</i>(3stap), <i>function::caller</i>(3stap), <i>function::caller_addr</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
