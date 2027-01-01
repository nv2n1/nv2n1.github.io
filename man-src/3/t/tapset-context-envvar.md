---
title: "tapset::context-envvar(3)"
name: "tapset-context-envvar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-context-envvar/"
description: "tapset::context-envvar – systemtap context-envvar tapset"
---

<p>tapset::context-envvar – systemtap context-envvar tapset</p>
 <h2>DESCRIPTION</h2><p> Context functions provide additional information about where an event occurred. These functions can provide information such as a backtrace to where the event occurred and the current register values for the processor.</p>

<dl> 
<dt><b>env_var</b></dt> 
<dd>Fetch environment variable from current process</dd>
<dd>See <i>function::env_var</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::env_var</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
