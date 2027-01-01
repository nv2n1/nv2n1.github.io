---
title: "tapset::panic(3)"
name: "tapset-panic"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-panic/"
description: "tapset::panic – systemtap panic tapset"
---

<p>tapset::panic – systemtap panic tapset</p>
 <h2>DESCRIPTION</h2><p> Functions in the panic tapset allow a probe handler to invoke <br/> the system panic routine with a user-specified message.</p>
<p> <br/> This may be used with a crash dump collection facility such as <br/> kexec/kdump in order to capture data for post-mortem debugging.</p>
<p> <br/> Due to the fact that this will bring the system to an immediate <br/> halt the functions in this tapset require guru mode.</p>

<dl> 
<dt><b>panic</b></dt> 
<dd>trigger a panic</dd>
<dd>See <i>function::panic</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::panic</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
