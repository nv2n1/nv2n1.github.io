---
title: "tapset::json(3)"
name: "tapset-json"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-json/"
description: "tapset::json – systemtap json tapset"
---

<p>tapset::json – systemtap json tapset</p>
 <h2>DESCRIPTION</h2><p> The JSON tapset provides probes, functions, and macros to generate <br/> a JSON metadata and data file. The JSON metadata file is located in <br/> /proc/systemtap/MODULE/metadata.json. The JSON data file is located <br/> in /proc/systemtap/MODULE/data.json. The JSON data file is updated <br/> with current data every time the file is read.</p>

<dl> 
<dt><b>json_set_prefix</b></dt> 
<dd>Set the metric prefix.</dd>
<dd>See <i>function::json_set_prefix</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>json_add_numeric_metric</b></dt> 
<dd>Add a numeric metric</dd>
<dd>See <i>function::json_add_numeric_metric</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>json_add_string_metric</b></dt> 
<dd>Add a string metric</dd>
<dd>See <i>function::json_add_string_metric</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>json_add_array</b></dt> 
<dd>Add an array</dd>
<dd>See <i>function::json_add_array</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>json_add_array_numeric_metric</b></dt> 
<dd>Add a numeric metric to an array</dd>
<dd>See <i>function::json_add_array_numeric_metric</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>json_add_array_string_metric</b></dt> 
<dd>Add a string metric to an array</dd>
<dd>See <i>function::json_add_array_string_metric</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>json_data</b></dt> 
<dd>Fires whenever JSON data is wanted by a reader.</dd>
<dd>See <i>probe::json_data</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>@json_output_data_start</b></dt> 
<dd>Start the json output.</dd>
<dd>See <i>macro::json_output_data_start</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>@json_output_string_value</b></dt> 
<dd>Output a string value.</dd>
<dd>See <i>macro::json_output_string_value</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>@json_output_numeric_value</b></dt> 
<dd>Output a numeric value.</dd>
<dd>See <i>macro::json_output_numeric_value</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>@json_output_array_string_value</b></dt> 
<dd>Output a string value for metric in an array.</dd>
<dd>See <i>macro::json_output_array_string_value</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>@json_output_array_numeric_value</b></dt> 
<dd>Output a numeric value for metric in an array.</dd>
<dd>See <i>macro::json_output_array_numeric_value</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>@json_output_data_end</b></dt> 
<dd>End the json output.</dd>
<dd>See <i>macro::json_output_data_end</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::json_set_prefix</i>(3stap), <i>function::json_add_numeric_metric</i>(3stap), <i>function::json_add_string_metric</i>(3stap), <i>function::json_add_array</i>(3stap), <i>function::json_add_array_numeric_metric</i>(3stap), <i>function::json_add_array_string_metric</i>(3stap), <i>probe::json_data</i>(3stap), <i>macro::json_output_data_start</i>(3stap), <i>macro::json_output_string_value</i>(3stap), <i>macro::json_output_numeric_value</i>(3stap), <i>macro::json_output_array_string_value</i>(3stap), <i>macro::json_output_array_numeric_value</i>(3stap), <i>macro::json_output_data_end</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
