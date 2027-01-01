---
title: "function::cputime_to_string(3)"
name: "function-cputime_to_string"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-cputime_to_string/"
description: "function::cputime_to_string – Human readable string for given cputime"
---

<p>function::cputime_to_string – Human readable string for given cputime</p> <h2>SYNOPSIS</h2>
<pre><code>    cputime_to_string:string(cputime:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>cputime</i></p>
<p>Time to translate.</p> <h2>DESCRIPTION</h2>
<p>Equivalent to calling: msec_to_string (cputime_to_msecs (cputime).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::task_time</i>(3stap)</p>
