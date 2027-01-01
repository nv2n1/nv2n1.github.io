---
title: "function::system(3)"
name: "function-system"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-system/"
description: "function::system – Issue a command to the system"
---

<p>function::system – Issue a command to the system</p> <h2>SYNOPSIS</h2>
<pre><code>    system(cmd:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>cmd</i></p>
<p>the command to issue to the system</p> <h2>DESCRIPTION</h2>
<p>This function runs a command on the system. The command is started in the background some time after the current probe completes. The command is run with the same UID as the user running the stap or staprun command. The runtime may impose a relatively short length limit on the command string. Exceeding it may print a warning.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::system</i>(3stap)</p>
