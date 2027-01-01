---
title: "probe::kprocess.release(3)"
name: "probe-kprocess-release"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-kprocess-release/"
description: "probe::kprocess.release – Process released"
---

<p>probe::kprocess.release – Process released</p> <h2>SYNOPSIS</h2>
<pre><code>kprocess.release </code></pre><h2>VALUES</h2>
<p><i>released_pid</i></p>
<p>PID of the process being released</p>
<p><i>released_tid</i></p>
<p>TID of the task being released</p>
<p><i>pid</i></p>
<p>Same as <i>released_pid</i> for compatibility (deprecated)</p>
<p><i>task</i></p>
<p>A task handle to the process being released</p> <h2>CONTEXT</h2>
<p>The context of the parent, if it wanted notification of this process' termination, else the context of the process itself.</p> <h2>DESCRIPTION</h2>
<p>Fires when a process is released from the kernel. This always follows a kprocess.exit, though it may be delayed somewhat if the process waits in a zombie state.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::kprocess</i>(3stap)</p>
