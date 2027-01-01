---
title: "function::remote_id(3)"
name: "function-remote_id"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-remote_id/"
description: "function::remote_id – The index of this instance in a remote execution."
---

<p>function::remote_id – The index of this instance in a remote execution.</p> <h2>SYNOPSIS</h2>
<pre><code>    remote_id:long()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns a number 0..N, which is the unique index of this particular script execution from a swarm of “stap --remote A --remote B ...” runs, and is the same number “stap --remote-prefix” would print. The function returns -1 if the script was not launched with “stap --remote”, or if the remote staprun/stapsh are older than version 1.7.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
