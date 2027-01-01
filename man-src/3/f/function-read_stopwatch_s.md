---
title: "function::read_stopwatch_s(3)"
name: "function-read_stopwatch_s"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-read_stopwatch_s/"
description: "function::read_stopwatch_s – Reads the time in seconds for a stopwatch"
---

<p>function::read_stopwatch_s – Reads the time in seconds for a stopwatch</p> <h2>SYNOPSIS</h2>
<pre><code>    read_stopwatch_s:long(name:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>name</i></p>
<p>stopwatch name</p> <h2>DESCRIPTION</h2>
<p>Returns time in seconds for stopwatch <i>name</i>. Creates stopwatch <i>name</i> if it does not currently exist.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stopwatch</i>(3stap)</p>
