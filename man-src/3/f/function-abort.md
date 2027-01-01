---
title: "function::abort(3)"
name: "function-abort"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-abort/"
description: "function::abort – Immediately shutting down probing script."
---

<p>function::abort – Immediately shutting down probing script.</p> <h2>SYNOPSIS</h2>
<pre><code>    abort()</code></pre><h2>ARGUMENTS</h2>
<p>None</p> <h2>DESCRIPTION</h2>
<p>This is similar to <b>exit</b> but immediately aborts the current probe handler instead of waiting for its completion. Probe handlers already running on *other* CPU cores, however, will still continue to their completion. Unlike <b>error</b>, this function call cannot be caught by 'try ... catch'.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::logging</i>(3stap)</p>
