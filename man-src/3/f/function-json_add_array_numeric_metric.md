---
title: "function::json_add_array_numeric_metric(3)"
name: "function-json_add_array_numeric_metric"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-json_add_array_numeric_metric/"
description: "function::json_add_array_numeric_metric – Add a numeric metric to an array"
---

<p>function::json_add_array_numeric_metric – Add a numeric metric to an array</p> <h2>SYNOPSIS</h2>
<pre><code>    json_add_array_numeric_metric:long(array_name:string,metric_name:string,metric_description:string,metric_units:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>array_name</i></p>
<p>The name of the array the numeric metric should be added to.</p>
<p><i>metric_name</i></p>
<p>The name of the numeric metric.</p>
<p><i>metric_description</i></p>
<p>Metric description. An empty string can be used.</p>
<p><i>metric_units</i></p>
<p>Metic units. An empty string can be used.</p> <h2>DESCRIPTION</h2>
<p>This function adds a numeric metric to an array, setting up everything needed.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::json</i>(3stap)</p>
