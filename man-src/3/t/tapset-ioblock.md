---
title: "tapset::ioblock(3)"
name: "tapset-ioblock"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-ioblock/"
description: "tapset::ioblock – systemtap ioblock tapset"
---

<p>tapset::ioblock – systemtap ioblock tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>ioblock.request</b></dt> 
<dd>Fires whenever making a generic block I/O request.</dd>
<dd>See <i>probe::ioblock.request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioblock.end</b></dt> 
<dd>Fires whenever a block I/O transfer is complete.</dd>
<dd>See <i>probe::ioblock.end</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioblock_trace.bounce</b></dt> 
<dd>Fires whenever a buffer bounce is needed for at least one page of a block IO request.</dd>
<dd>See <i>probe::ioblock_trace.bounce</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioblock_trace.request</b></dt> 
<dd>Fires just as a generic block I/O request is created for a bio.</dd>
<dd>See <i>probe::ioblock_trace.request</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ioblock_trace.end</b></dt> 
<dd>Fires whenever a block I/O transfer is complete.</dd>
<dd>See <i>probe::ioblock_trace.end</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>probe::ioblock.request</i>(3stap), <i>probe::ioblock.end</i>(3stap), <i>probe::ioblock_trace.bounce</i>(3stap), <i>probe::ioblock_trace.request</i>(3stap), <i>probe::ioblock_trace.end</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
