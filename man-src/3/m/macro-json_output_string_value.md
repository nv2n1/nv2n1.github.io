---
title: "macro::json_output_string_value(3)"
name: "macro-json_output_string_value"
section: "3"
letter: "m"
url: "/docs/linux/man/3-macro-json_output_string_value/"
description: "macro::json_output_string_value – Output a string value."
---

<p>macro::json_output_string_value – Output a string value.</p> <h2>SYNOPSIS</h2>
<pre><code>    @json_output_string_value(name,value)</code></pre><h2>ARGUMENTS</h2>
<p><i>name</i></p>
<p>The name of the string metric.</p>
<p><i>value</i></p>
<p>The string value to output.</p> <h2>DESCRIPTION</h2>
<p>The json_output_string_value macro is designed to be called from the 'json_data' probe in the user's script to output a metric's string value. This metric should have been added with <b>json_add_string_metric</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::json</i>(3stap)</p>
