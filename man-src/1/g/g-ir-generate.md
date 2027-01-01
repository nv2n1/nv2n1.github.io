---

title: "g-ir-generate(1)"
name: "g-ir-generate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-ir-generate/"
description: "g-ir-generate – Typelib generator"
---

<p>g-ir-generate – Typelib generator</p> <h2>SYNOPSIS</h2>
<pre><code>g-ir-generate [OPTION...] FILES...</code></pre><h2>DESCRIPTION</h2>
<p>g-ir-generate is an GIR generator, using the repository API. It generates GIR files from a raw typelib or in a shared library (<b>--shlib</b>). The output will be written to standard output unless the <b>--output</b> is specified.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--shlib<b>=</b></b><i><b>FILENAME</b></i></dt> 
<dd>The shared library to read the symbols from.</dd> 
<dt><b>--output<b>=</b></b><i><b>FILENAME</b></i></dt> 
<dd>Save the resulting output in FILENAME.</dd> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit</dd>
</dl><h2>BUGS</h2>
<p>Report bugs at <i>https://gitlab.gnome.org/GNOME/gobject-introspection/issues</i></p> <h2>HOMEPAGE AND CONTACT</h2>
<p><i>https://gi.readthedocs.io/</i></p> <h2>AUTHORS</h2>
<p>Mattias Clasen</p>
