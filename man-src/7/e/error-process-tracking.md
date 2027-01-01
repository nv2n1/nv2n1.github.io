---
title: "error::process-tracking(7)"
name: "error-process-tracking"
section: "7"
letter: "e"
url: "/docs/linux/man/7-error-process-tracking/"
description: "warning::process-tracking – process-tracking facilities are not available"
---

<p>warning::process-tracking – process-tracking facilities are not available</p>

 <h2>DESCRIPTION</h2>
<p>These errors and warnings occur when the kernel systemtap is running on lacks support for user-space process tracking facilities.</p>
 <h3>COMPILE-TIME ERROR</h3>
<p>The error</p>
 <pre>ERROR: user-space process-tracking facilities not available</pre><p>occurs when the script contains a uprobes probe point that the current kernel does not support.</p>
 <h3>RUNTIME WARNINGS</h3>
<p>The warning,</p>
 <pre>WARNING: process-tracking facilities are not available in this kernel</pre><p>and the related message,</p>
 <pre>WARNING: cannot track target in process '...'</pre><p>both occur at runtime when running on a kernel (generally an older version) that has neither utrace functionality nor an acceptable substitute.</p>
<p>The script should still load and run. However, probes that rely on availability of process-tracking facilities will silently fail to trigger.</p>
 <h2>RESOLVING THE ISSUE</h2>
<p>If process-tracking functionality is absolutely necessary, either a kernel version newer than 3.5 is needed, or an older version must be compiled with appropriate utrace patches.</p>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>error::reporting</i>(7stap)</pre>
