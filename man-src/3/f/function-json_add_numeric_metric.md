---
title: "function::json_add_numeric_metric(3)"
name: "function-json_add_numeric_metric"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-json_add_numeric_metric/"
description: "function::json_add_numeric_metric – Add a numeric metric"
---

<p>function::json_add_numeric_metric – Add a numeric metric</p> <h2>SYNOPSIS</h2>
<pre><code>    json_add_numeric_metric:long(name:string,description:string,units:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>name</i></p>
<p>The name of the numeric metric.</p>
<p><i>description</i></p>
<p>Metric description. An empty string can be used.</p>
<p><i>units</i></p>
<p>Metic units. An empty string can be used.</p> <h2>DESCRIPTION</h2>
<p>This function adds a numeric metric, setting up everything needed.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::json</i>(3stap)</p>
