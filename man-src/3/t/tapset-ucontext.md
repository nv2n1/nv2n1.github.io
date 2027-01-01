---
title: "tapset::ucontext(3)"
name: "tapset-ucontext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-ucontext/"
description: "tapset::ucontext – systemtap ucontext tapset"
---

<p>tapset::ucontext – systemtap ucontext tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>umodname</b></dt> 
<dd>Returns the (short) name of the user module.</dd>
<dd>See <i>function::umodname</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ucallers</b></dt> 
<dd>Return first n elements of user stack backtrace</dd>
<dd>See <i>function::ucallers</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::umodname</i>(3stap), <i>function::ucallers</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
