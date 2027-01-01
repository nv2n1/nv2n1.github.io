---
title: "function::target(3)"
name: "function-target"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-target/"
description: "function::target – Return the process ID of the target process"
---

<p>function::target – Return the process ID of the target process</p> <h2>SYNOPSIS</h2>
<pre><code>    target:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the process ID of the target process. This is useful in conjunction with the -x PID or -c CMD command-line options to stap. An example of its use is to create scripts that filter on a specific process.</p>
<p>-x &lt;pid&gt; <b>target</b> returns the pid specified by -x</p>
<p>-c &lt;command&gt; <b>target</b> returns the pid for the executed command specified by -c</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
