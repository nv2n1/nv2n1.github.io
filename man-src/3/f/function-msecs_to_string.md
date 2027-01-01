---
title: "function::msecs_to_string(3)"
name: "function-msecs_to_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-msecs_to_string/"
description: "function::msecs_to_string – Human readable string for given milliseconds"
---

<p>function::msecs_to_string – Human readable string for given milliseconds</p> <h2>SYNOPSIS</h2>
<pre><code>    msecs_to_string:string(msecs:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>msecs</i></p>
<p>Number of milliseconds to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns a string representing the number of milliseconds as a human readable string consisting of “XmY.ZZZs”, where X is the number of minutes, Y is the number of seconds and ZZZ is the number of milliseconds.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task_time</i>(3stap)</p>
