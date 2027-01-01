---
title: "tapset::loadavg(3)"
name: "tapset-loadavg"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-loadavg/"
description: "tapset::loadavg – systemtap loadavg tapset"
---

<p>tapset::loadavg – systemtap loadavg tapset</p>
 <h2>DESCRIPTION</h2><p> Functions in the loadavg tapset allow a probe handler to capture <br/> the load average.</p>

<dl> 
<dt><b>get_loadavg_index</b></dt> 
<dd>Get the load average for a specified interval</dd>
<dd>See <i>function::get_loadavg_index</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>sprint_loadavg</b></dt> 
<dd>Report a pretty-printed load average</dd>
<dd>See <i>function::sprint_loadavg</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::get_loadavg_index</i>(3stap), <i>function::sprint_loadavg</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
