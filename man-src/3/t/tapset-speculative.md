---
title: "tapset::speculative(3)"
name: "tapset-speculative"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-speculative/"
description: "tapset::speculative – systemtap speculative tapset"
---

<p>tapset::speculative – systemtap speculative tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>speculation</b></dt> 
<dd>Allocate a new id for speculative output</dd>
<dd>See <i>function::speculation</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>speculate</b></dt> 
<dd>Store a string for possible output later</dd>
<dd>See <i>function::speculate</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>discard</b></dt> 
<dd>Discard all output related to a speculation buffer</dd>
<dd>See <i>function::discard</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>commit</b></dt> 
<dd>Write out all output related to a speculation buffer</dd>
<dd>See <i>function::commit</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::speculation</i>(3stap), <i>function::speculate</i>(3stap), <i>function::discard</i>(3stap), <i>function::commit</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
