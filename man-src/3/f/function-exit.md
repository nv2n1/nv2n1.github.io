---
title: "function::exit(3)"
name: "function-exit"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-exit/"
description: "function::exit – Start shutting down probing script."
---

<p>function::exit – Start shutting down probing script.</p> <h2>SYNOPSIS</h2>
<pre><code>    exit()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This only enqueues a request to start shutting down the script. New probes will not fire (except “end” probes), but all currently running ones may complete their work.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
