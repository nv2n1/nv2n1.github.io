---
title: "enaml-run(1)"
name: "enaml-run"
section: "1"
letter: "e"
url: "/docs/linux/man/1-enaml-run/"
description: "enaml-run – Command-line tool to run .enaml files"
---

<p>enaml-run – Command-line tool to run .enaml files</p> <h2>SYNOPSIS</h2>
<pre><code>enaml-run [OPTIONS] ENAML_FILE [SCRIPT_ARGUMENTS]</code></pre><h2>DESCRIPTION</h2>
<p><b>enaml-run</b> is a shortcut to run an enaml file using the default QtApplication. It can be used during development or to display most of the provided examples.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-c</b> &quot;COMPONENT&quot;, <b>--component</b> &quot;COMPONENT&quot;</dt> 
<dd>Specify the component to display. If not specifiied the <i>enamldef</i> class &quot;Main&quot; is used.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  enaml-run /usr/share/doc/python3-enaml/examples/tutorial/hello_world/hello_world_view.enaml
</pre> <h2>AUTHOR</h2>
<p>Alexander Sulfrian, 2025</p>
