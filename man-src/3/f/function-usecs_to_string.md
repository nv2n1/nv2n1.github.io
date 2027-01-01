---
title: "function::usecs_to_string(3)"
name: "function-usecs_to_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-usecs_to_string/"
description: "function::usecs_to_string – Human readable string for given microseconds"
---

<p>function::usecs_to_string – Human readable string for given microseconds</p> <h2>SYNOPSIS</h2>
<pre><code>    usecs_to_string:string(usecs:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>usecs</i></p>
<p>Number of microseconds to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns a string representing the number of microseconds as a human readable string consisting of “XmY.ZZZZZZs”, where X is the number of minutes, Y is the number of seconds and ZZZZZZ is the number of microseconds.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task_time</i>(3stap)</p>
