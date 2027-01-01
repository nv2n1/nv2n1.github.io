---
title: "probe::kprocess.exec(3)"
name: "probe-kprocess-exec"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-kprocess-exec/"
description: "probe::kprocess.exec – Attempt to exec to a new program"
---

<p>probe::kprocess.exec – Attempt to exec to a new program</p> <h2>SYNOPSIS</h2>
<pre><code>kprocess.exec </code></pre><h2>VALUES</h2>
<p><i>args</i></p>
<p>The arguments to pass to the new executable, including the 0th arg (SystemTap v2.5+)</p>
<p><i>name</i></p>
<p>Name of the system call (“execve”) (SystemTap v2.5+)</p>
<p><i>argstr</i></p>
<p>A string containing the filename followed by the arguments to pass, excluding 0th arg (SystemTap v2.5+)</p>
<p><i>filename</i></p>
<p>The path to the new executable</p> <h2>CONTEXT</h2>
<p>The caller of exec.</p> <h2>DESCRIPTION</h2>
<p>Fires whenever a process attempts to exec to a new program. Aliased to the syscall.execve probe in SystemTap v2.5+.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::kprocess</i>(3stap)</p>
