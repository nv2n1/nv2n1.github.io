---
title: "macro::json_output_array_numeric_value(3)"
name: "macro-json_output_array_numeric_value"
section: "3"
letter: "m"
url: "/docs/linux/man/3-macro-json_output_array_numeric_value/"
description: "macro::json_output_array_numeric_value – Output a numeric value for metric in an array."
---

<p>macro::json_output_array_numeric_value – Output a numeric value for metric in an array.</p> <h2>SYNOPSIS</h2>
<pre><code>    @json_output_array_numeric_value(array_name,array_index,metric_name,value)</code></pre><h2>ARGUMENTS</h2>
<p><i>array_name</i></p>
<p>The name of the array.</p>
<p><i>array_index</i></p>
<p>The array index (as a string) indicating where to store the numeric value.</p>
<p><i>metric_name</i></p>
<p>The name of the numeric metric.</p>
<p><i>value</i></p>
<p>The numeric value to output.</p> <h2>DESCRIPTION</h2>
<p>The json_output_array_numeric_value macro is designed to be called from the 'json_data' probe in the user's script to output a metric's numeric value that is in an array. This metric should have been added with <b>json_add_array_numeric_metric</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::json</i>(3stap)</p>
