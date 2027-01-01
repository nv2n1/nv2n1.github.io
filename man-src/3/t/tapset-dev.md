---
title: "tapset::dev(3)"
name: "tapset-dev"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-dev/"
description: "tapset::dev – systemtap dev tapset"
---

<p>tapset::dev – systemtap dev tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>MAJOR</b></dt> 
<dd>Extract major device number from a kernel device number (kdev_t)</dd>
<dd>See <i>function::MAJOR</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>MINOR</b></dt> 
<dd>Extract minor device number from a kernel device number (kdev_t)</dd>
<dd>See <i>function::MINOR</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>MKDEF</b></dt> 
<dd>Creates a value that can be compared to a kernel device number (kdev_t)</dd>
<dd>See <i>function::MKDEF</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>usrdev2kerndev</b></dt> 
<dd>Converts a user-space device number into the format used in the kernel</dd>
<dd>See <i>function::usrdev2kerndev</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::MAJOR</i>(3stap), <i>function::MINOR</i>(3stap), <i>function::MKDEF</i>(3stap), <i>function::usrdev2kerndev</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
