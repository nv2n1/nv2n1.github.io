---
title: "warning::pass5(7)"
name: "warning-pass5"
section: "7"
letter: "w"
url: "/docs/linux/man/7-warning-pass5/"
description: "warning::pass5 – systemtap pass-5 warnings"
---

<p>warning::pass5 – systemtap pass-5 warnings</p>

 <h2>DESCRIPTION</h2>
<p>Warnings that occur during pass 5 (execution) can have a variety of causes.</p>

<dl> 
<dt>probe insertion errors</dt> 
<dd>With any of the systemtap runtimes, it may be possible that the backends are unable to insert probe points requested by the systemtap script. For example, you may see errors such as  </dd>
</dl> <pre>WARNING: probe [...] registration error (rc -524)</pre><p>(524 is a kernel error code for ENOTSUPP). These situations are out of systemtap's control, and result in some probes not receiving any hits. This may be caused by temporary resource constraints or permanent problems. One common permanent problem is such a probe point being placed at instructions that the runtime (kernel kprobes, uprobes or dyninst) cannot decode or intercept. A possible workaround is to move the probe points slightly in the script, so as to target a nearby statement, or a caller, or a callee. See also <i>error::dwarf</i>(7stap).</p>
 <h2>GATHERING MORE INFORMATION</h2>
<p>Increasing the verbosity of pass-5 with an option such as <i>--vp 00001</i> can help pinpoint the problem.</p>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>http://sourceware.org/systemtap/wiki/TipExhaustedResourceErrors</i>,
<i>error::pass5</i>(7stap),
<i>error::reporting</i>(7stap)
<i>error::dwarf</i>(7stap)</pre>
