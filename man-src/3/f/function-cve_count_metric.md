---
title: "function::cve_count_metric(3)"
name: "function-cve_count_metric"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-cve_count_metric/"
description: "function::cve_count_metric – Increment the count of key"
---

<p>function::cve_count_metric – Increment the count of key</p> <h2>SYNOPSIS</h2>
<pre><code>    cve_count_metric(key:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>key</i></p>
<p>The metric</p> <h2>DESCRIPTION</h2>
<p>This function increments the count of the metric key by 1. The metrics can be accessed in /proc/systemtap/MODULE_NAME/__prometheus</p> <h2>SEE ALSO0</h2>
<p><i>tapset::livepatch</i>(3stap)</p>
