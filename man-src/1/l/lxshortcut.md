---

title: "lxshortcut(1)"
name: "lxshortcut"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxshortcut/"
description: "lxshortcut – desktop entry file editor"
---

<p>lxshortcut – desktop entry file editor</p> <h2>SYNOPSIS</h2>
<pre><code>lxshortcut [ -i input-file ] [ -o output-file ]</code></pre><h2>DESCRIPTION</h2>
<p>lxshortcut is a simple application that uses LibFM file properties dialog window to change properties of a desktop entry - icon, display name, path and arguments of execution, etc.</p> <h2>OPTIONS</h2>
<p>At least one option should be specified and if <i>output-file</i> isn't specified then <i>input-file</i> will be used to make a result - either full path or path in XDG specified user data directory for menu entries.</p>
<dl> 
<dt><b>-i</b><i> input-file</i><b>, --input=</b><i>input-file</i></dt> 
<dd>use <i>input-file</i> as source for editing, it may be some XDG menu entry if no full path is specified or custom path to some file</dd> 
<dt><b>-o</b><i> output-file</i><b>, --output=</b><i>output-file</i></dt> 
<dd>write result into <i>output-file</i></dd>
</dl> <h2>SEE ALSO</h2>
<p>XDG Desktop Entry Specification</p> <h2>AUTHOR</h2>
<p>lxshortcut was written by Hong Jen Yee &lt;pcman.tw@gmail.com&gt; and modified by Andriy Grytsenko &lt;andrej@rep.kiev.ua&gt;.</p>
<p>This manual page was written by Andriy Grytsenko &lt;andrej@rep.kiev.ua&gt;.</p>
