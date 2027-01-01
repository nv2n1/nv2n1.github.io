---
title: "error::pass3(7)"
name: "error-pass3"
section: "7"
letter: "e"
url: "/docs/linux/man/7-error-pass3/"
description: "error::pass3 – systemtap pass-3 errors"
---

<p>error::pass3 – systemtap pass-3 errors</p>
 <h2>DESCRIPTION</h2>
<p>Errors during pass 3 (translation) occur only rarely.</p>

<dl> 
<dt>unsupported code generation</dt> 
<dd>Some script language constructs are not available in every probe point. For example, the <i>@perf()</i> counter-reading function may only be used in <i>process.*</i> probes.  </dd>
</dl> <h2>GATHERING MORE INFORMATION</h2>
<p>Increasing the verbosity of pass-3 with an option such as <i>--vp 002</i> may help pinpoint the problem.</p>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>stapprobes</i>(3stap)
<i>error::reporting</i>(7stap)</pre>
