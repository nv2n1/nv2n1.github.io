---

title: "gtk-builder-convert(1)"
name: "gtk-builder-convert"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gtk-builder-convert/"
description: "gtk-builder-convert – Glade file conversion utility"
---

<p>gtk-builder-convert – Glade file conversion utility</p> <h2>SYNOPSIS</h2>
<pre><code>gtk-builder-convert [--skip-windows] [--target-version version] [--root name] {input} {output}</code></pre><h2>DESCRIPTION</h2>
<p><b>gtk-builder-convert</b> converts glade files into XML files which can be loaded with GtkBuilder.</p>
<p>It expects the name of a glade file as the first argument, and writes its output the file specified as the second argument.</p> <h2>OPTIONS</h2>
<p>--skip-windows, -w</p>
<p>Convert everything but GtkWindow subclasses.</p>
<p>--target-version, -t</p>
<p>Some widgets and properties are different between GTK+ versions 2.0 and 3.0, so this option allows to set the desired GTK+ target version.</p>
<p>--root, -r</p>
<p>Convert only the widget named <i>name</i> and its children.</p> <h2>BUGS</h2>
<p>Toolbars are not handled.</p>
<p>Support for accessibility is not yet implemented.</p>
<p>The script requires a python interpreter to run.</p>
