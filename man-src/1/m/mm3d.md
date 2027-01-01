---

title: "mm3d(1)"
name: "mm3d"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mm3d/"
description: "mm3d – Maverick Model 3D"
---

<p>mm3d – Maverick Model 3D</p> <h2>SYNOPSIS</h2>
<pre><code>mm3d [options] files...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mm3d</b> command.</p>
<p><b>mm3d</b> is an OpenGL-based 3D model editor that works with triangle-based models. It supports multi-level undo, skeletal animations, simple texturing, scripting, command-line batch processing, and a plugin system for adding new model and image filters. Complete online help is included. It is designed to be easy to use and easy to extend with plugins and scripts.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below. For a complete description, see the Info files.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print command line help and exit</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version information and exit</dd> 
<dt><b>-b, --batch</b></dt> 
<dd>Batch mode (exit after processing command line)</dd> 
<dt><b>-s, --save</b></dt> 
<dd>Save command line changes to model files</dd> 
<dt><b>--convert [format]</b></dt> 
<dd>Save models to format [format]</dd> 
<dt><b>--no-plugins</b></dt> 
<dd>Disable all plugins</dd> 
<dt><b>--no-plugin [foo]</b></dt> 
<dd>Disable plugin [foo]</dd> 
<dt><b>--sysinfo</b></dt> 
<dd>Display system information (for bug reports)</dd> 
<dt><b>--debug</b></dt> 
<dd>Display debug messages in console</dd> 
<dt><b>--warnings</b></dt> 
<dd>Display warning messages in console</dd> 
<dt><b>--errors</b></dt> 
<dd>Display error messages in console</dd> 
<dt><b>--no-debug</b></dt> 
<dd>Do not display debug messages in console</dd> 
<dt><b>--no-warnings</b></dt> 
<dd>Do not display warning messages in console</dd> 
<dt><b>--no-errors</b></dt> 
<dd>Do not display error messages in console</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-blender/">blender</a></b>(1), <b>wings3d</b>(1).</p> <h2>AUTHOR</h2>
<p>mm3d was written by Kevin Worcester, and is now maintained by Zack Middleton.</p>
<p>This manual page was written by Gürkan Myczko &lt;gurkan@phys.ethz.ch&gt;, for the Debian project (but may be used by others).</p>
