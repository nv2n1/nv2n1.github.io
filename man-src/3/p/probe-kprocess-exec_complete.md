---
title: "probe::kprocess.exec_complete(3)"
name: "probe-kprocess-exec_complete"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-kprocess-exec_complete/"
description: "probe::kprocess.exec_complete – Return from exec to a new program"
---

<p>probe::kprocess.exec_complete – Return from exec to a new program</p> <h2>SYNOPSIS</h2>
<pre><code>kprocess.exec_complete </code></pre><h2>VALUES</h2>
<p><i>retstr</i></p>
<p>A string representation of errno (SystemTap v2.5+)</p>
<p><i>success</i></p>
<p>A boolean indicating whether the exec was successful</p>
<p><i>errno</i></p>
<p>The error number resulting from the exec</p>
<p><i>name</i></p>
<p>Name of the system call (“execve”) (SystemTap v2.5+)</p> <h2>CONTEXT</h2>
<p>On success, the context of the new executable. On failure, remains in the context of the caller.</p> <h2>DESCRIPTION</h2>
<p>Fires at the completion of an exec call. Aliased to the syscall.execve.return probe in SystemTap v2.5+.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::kprocess</i>(3stap)</p>
