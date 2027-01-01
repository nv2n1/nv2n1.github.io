---
title: "function::nsecs_to_string(3)"
name: "function-nsecs_to_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-nsecs_to_string/"
description: "function::nsecs_to_string – Human readable string for given nanoseconds"
---

<p>function::nsecs_to_string – Human readable string for given nanoseconds</p> <h2>SYNOPSIS</h2>
<pre><code>    nsecs_to_string:string(nsecs:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>nsecs</i></p>
<p>Number of nanoseconds to translate.</p> <h2>DESCRIPTION</h2>
<p>Returns a string representing the number of nanoseconds as a human readable string consisting of “XmY.ZZZZZZs”, where X is the number of minutes, Y is the number of seconds and ZZZZZZZZZ is the number of nanoseconds.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task_time</i>(3stap)</p>
