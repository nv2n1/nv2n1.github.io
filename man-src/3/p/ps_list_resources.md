---
title: "PS_list_resources(3)"
name: "ps_list_resources"
section: "3"
letter: "p"
url: "/docs/linux/man/3-ps_list_resources/"
description: "PS_list_resources – List all resources"
---

<p>PS_list_resources – List all resources</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pslib.h&gt;
void PS_list_resources(PSDoc *psdoc)</code></pre><h2>DESCRIPTION</h2>
<p>Lists all resources, which has been set so far. Resources are special kind of parameters which are also set with PS_set_parameter(3). A parameter becomes a resource if its value is itself a name/value pair separated by an equal sign. Common resources are often files but can also be properties of a character as for example the left and right margin protusion. This function is mostly used for debugging. The output is printed to stdout.</p> <h2>SEE ALSO</h2>
<p>PS_list_values(3), PS_list_parameters(3)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Uwe Steinmann uwe@steinmann.cx.</p>
