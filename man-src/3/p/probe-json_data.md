---
title: "probe::json_data(3)"
name: "probe-json_data"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-json_data/"
description: "probe::json_data – Fires whenever JSON data is wanted by a reader."
---

<p>probe::json_data – Fires whenever JSON data is wanted by a reader.</p> <h2>SYNOPSIS</h2>
<pre><code>json_data </code></pre><h2>VALUES</h2>
<p>None</p> <h2>CONTEXT</h2>
<p>This probe fires when the JSON data is about to be read. This probe must gather up data and then call the following macros to output the data in JSON format. First, @<b>json_output_data_start</b> must be called. That call is followed by one or more of the following (one call for each data item): @<b>json_output_string_value</b>, @<b>json_output_numeric_value</b>, @<b>json_output_array_string_value</b>, and @<b>json_output_array_numeric_value</b>. Finally @<b>json_output_data_end</b> must be called.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::json</i>(3stap)</p>
