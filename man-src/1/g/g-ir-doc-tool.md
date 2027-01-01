---
title: "g-ir-doc-tool(1)"
name: "g-ir-doc-tool"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-ir-doc-tool/"
description: "g-ir-doc-tool – Documentation builder"
---

<p>g-ir-doc-tool – Documentation builder</p> <h2>SYNOPSIS</h2>
<pre><code>g-ir-doc-tool [OPTION...] GIRFILE</code></pre><h2>DESCRIPTION</h2>
<p>g-ir-doc-tool builds library documentation directly from .gir files. The output is adjusted according to which programming language you're generating docs for.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--output<b>=</b></b><i><b>DIRECTORY</b></i></dt> 
<dd>Save the resulting output in DIRECTORY.</dd> 
<dt><b>--format<b>=</b></b><i><b>FORMAT</b></i></dt> 
<dd>Output format. One of devdocs, mallard or sections.</dd> 
<dt><b>--language<b>=</b></b><i><b>LANGUAGE</b></i></dt> 
<dd>Output language. One of c, python, or gjs.</dd> 
<dt><b>--add-include-path<b>=</b></b><i><b>DIRECTORY</b></i></dt> 
<dd>Adds a directory which will be used to find includes inside the GIR format.</dd> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit</dd> 
<dt><b>--write-sections-file</b></dt> 
<dd>Backwards-compatible equivalent to -f sections.</dd>
</dl><h2>BUGS</h2>
<p>Report bugs at <i>https://gitlab.gnome.org/GNOME/gobject-introspection/issues</i></p> <h2>HOMEPAGE AND CONTACT</h2>
<p><i>https://gi.readthedocs.io/</i></p> <h2>AUTHORS</h2>
<p>David King</p>
