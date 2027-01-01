---
title: "function::get_loadavg_index(3)"
name: "function-get_loadavg_index"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-get_loadavg_index/"
description: "function::get_loadavg_index – Get the load average for a specified interval"
---

<p>function::get_loadavg_index – Get the load average for a specified interval</p> <h2>SYNOPSIS</h2>
<pre><code>    get_loadavg_index:long(indx:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>indx</i></p>
<p>The load average interval to capture.</p> <h2>DESCRIPTION</h2>
<p>This function returns the load average at a specified interval. The three load average values 1, 5 and 15 minute average corresponds to indexes 0, 1 and 2 of the avenrun array - see linux/sched.h. Please note that the truncated-integer portion of the load average is returned. If the specified index is out-of-bounds, then an error message and exception is thrown.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::loadavg</i>(3stap)</p>
