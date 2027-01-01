---
title: "function::remote_uri(3)"
name: "function-remote_uri"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-remote_uri/"
description: "function::remote_uri – The name of this instance in a remote execution."
---

<p>function::remote_uri – The name of this instance in a remote execution.</p> <h2>SYNOPSIS</h2>
<pre><code>    remote_uri:string()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This function returns the remote host used to invoke this particular script execution from a swarm of “stap --remote” runs. It may not be unique among the swarm. The function returns an empty string if the script was not launched with “stap --remote”.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::context</i>(3stap)</p>
