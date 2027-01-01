---
title: "function::json_set_prefix(3)"
name: "function-json_set_prefix"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-json_set_prefix/"
description: "function::json_set_prefix – Set the metric prefix."
---

<p>function::json_set_prefix – Set the metric prefix.</p> <h2>SYNOPSIS</h2>
<pre><code>    json_set_prefix:long(prefix:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>prefix</i></p>
<p>The prefix name to be used.</p> <h2>DESCRIPTION</h2>
<p>This function sets the “prefix”, which is the name of the base of the metric hierarchy. Calling this function is optional, by default the name of the systemtap module is used.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::json</i>(3stap)</p>
