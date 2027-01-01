---
title: "function::cve_record_metric(3)"
name: "function-cve_record_metric"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-cve_record_metric/"
description: "function::cve_record_metric – Set the value of key"
---

<p>function::cve_record_metric – Set the value of key</p> <h2>SYNOPSIS</h2>
<pre><code>    cve_record_metric(key:string,value:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>key</i></p>
<p>The metric</p>
<p><i>value</i></p>
<p>The new value</p> <h2>DESCRIPTION</h2>
<p>This function sets the value of the metric key. The metrics can be accessed in /proc/systemtap/MODULE_NAME/__prometheus</p> <h2>SEE ALSO0</h2>
<p><i>tapset::livepatch</i>(3stap)</p>
