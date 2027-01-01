---
title: "probe::kprocess.exit(3)"
name: "probe-kprocess-exit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-kprocess-exit/"
description: "probe::kprocess.exit – Exit from process"
---

<p>probe::kprocess.exit – Exit from process</p> <h2>SYNOPSIS</h2>
<pre><code>kprocess.exit </code></pre><h2>VALUES</h2>
<p><i>code</i></p>
<p>The exit code of the process</p> <h2>CONTEXT</h2>
<p>The process which is terminating.</p> <h2>DESCRIPTION</h2>
<p>Fires when a process terminates. This will always be followed by a kprocess.release, though the latter may be delayed if the process waits in a zombie state.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::kprocess</i>(3stap)</p>
