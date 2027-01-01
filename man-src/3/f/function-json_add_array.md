---
title: "function::json_add_array(3)"
name: "function-json_add_array"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-json_add_array/"
description: "function::json_add_array – Add an array"
---

<p>function::json_add_array – Add an array</p> <h2>SYNOPSIS</h2>
<pre><code>    json_add_array:long(name:string,description:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>name</i></p>
<p>The name of the array.</p>
<p><i>description</i></p>
<p>Array description. An empty string can be used.</p> <h2>DESCRIPTION</h2>
<p>This function adds a array, setting up everything needed. Arrays contain other metrics, added with <b>json_add_array_numeric_metric</b> or <b>json_add_array_string_metric</b>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::json</i>(3stap)</p>
