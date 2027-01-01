---
title: "function::switch_file(3)"
name: "function-switch_file"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-switch_file/"
description: "function::switch_file – switch to the next output file"
---

<p>function::switch_file – switch to the next output file</p> <h2>SYNOPSIS</h2>
<pre><code>    switch_file()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function sends a signal to the stapio process, commanding it to rotate to the next output file when output is sent to file(s).</p>
<p>The mechanism of switching files was changed by upstream commit 5b39471380a238469c8fc18136f12600e5e9aec7 . With this commit, the rotation only works if there is some actual systemtap output.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::switchfile</i>(3stap)</p>
