---

title: "g-ir-compiler(1)"
name: "g-ir-compiler"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-ir-compiler/"
description: "g-ir-compiler – Typelib compiler"
---

<p>g-ir-compiler – Typelib compiler</p> <h2>SYNOPSIS</h2>
<pre><code>g-ir-compiler [OPTION...] GIRFILE</code></pre><h2>DESCRIPTION</h2>
<p>g-ir-compiler converts one or more GIR files into one or more typelib. The output will be written to standard output unless the <b>--output</b> is specified.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--output<b>=</b></b><i><b>FILENAME</b></i></dt> 
<dd>Save the resulting output in FILENAME.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Show verbose messages</dd> 
<dt><b>--debug</b></dt> 
<dd>Show debug messages</dd> 
<dt><b>--includedir<b>=</b></b><i><b>DIRECTORY</b></i></dt> 
<dd>Adds a directory which will be used to find includes inside the GIR format.</dd> 
<dt><b>--module<b>=</b></b><i><b>MODULE</b></i></dt> 
<dd>FIXME</dd> 
<dt><b>--shared-library<b>=</b></b><i><b>FILENAME</b></i></dt> 
<dd>Specifies the shared library where the symbols in the typelib can be found. The name of the library should not contain the ending shared library suffix.</dd> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit</dd>
</dl><h2>BUGS</h2>
<p>Report bugs at <i>https://gitlab.gnome.org/GNOME/gobject-introspection/issues</i></p> <h2>HOMEPAGE AND CONTACT</h2>
<p><i>https://gi.readthedocs.io/</i></p> <h2>AUTHORS</h2>
<p>Mattias Clasen</p>
