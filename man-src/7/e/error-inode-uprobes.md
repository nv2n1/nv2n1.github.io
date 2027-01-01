---
title: "error::inode-uprobes(7)"
name: "error-inode-uprobes"
section: "7"
letter: "e"
url: "/docs/linux/man/7-error-inode-uprobes/"
description: "error::inode-uprobes – limitations of inode-uprobes"
---

<p>error::inode-uprobes – limitations of inode-uprobes</p>
 <h2>DESCRIPTION</h2>
<p>The uprobes kernel facility introduced in Linux 3.5 aims to supplant the earlier out-of-tree utrace patch to enable user-space probing. There have been some functional limitations in inode-uprobes that preclude some systemtap constructs. Over time, we hope these regressions will be corrected.</p>

<dl> 
<dt>function.return probes</dt> 
<dd><i>process.function().return</i> probes require &quot;return-probes&quot; or &quot;uretprobes&quot; functionality, which was not implemented in the builtin inode-uprobes until kernel 3.10. If you cannot upgrade your kernel, consider using <i>process.statement()</i> probes placed on source line numbers at the function's return statements.  </dd> 
<dt>function.statement.absolute probes</dt> 
<dd>In utrace-equipped kernels, systemtap made it possible to address probes by literal addresses in the process virtual memory address space. The new inode-uprobes does not have this capability.   </dd>
</dl> <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>http://kernelnewbies.org/Linux_3.5</i>,
<i>http://sourceware.org/systemtap/wiki/utrace</i>,
<i>error::reporting</i>(7stap)</pre>
