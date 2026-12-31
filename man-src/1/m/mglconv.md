---

title: "mglconv(1)"
name: "mglconv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mglconv/"
description: "mglconv – Execute MathGL scripts to generate graphical output."
---

<p>mglconv – Execute MathGL scripts to generate graphical output.</p> <h2>SYNOPSIS</h2>
<pre><code>mglconv [parameters] scriptfile</code></pre><h2>DESCRIPTION</h2>
<p><b>mglconv</b> reads MGL scripts from <i>scriptfile</i> to produce plots of specified functions or data. Result can be saved in bitmap (PNG/JPEG/GIF/BMP) or vector (EPS/SVG/LaTeX/OFF/STL/OBJ/X3D) format. You can use <b>-</b> as file name for reading script from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1 string</b></dt> 
<dd>Set <i>string</i> as argument $1 for script.</dd> 
<dt><b>...</b></dt> 
 
<dt><b>-9 string</b></dt> 
<dd>Set <i>string</i> as argument $9 for script.</dd> 
<dt><b>-A value</b></dt> 
<dd>Add <i>value</i> into the list of animation parameters.</dd> 
<dt><b>-C v1:v2[:dv]</b></dt> 
<dd>Add values in range <i>v1:v2</i> with step <i>dv</i> (default is 1) into the list of animation parameters.</dd> 
<dt><b>-L locname</b></dt> 
<dd>Set the locale to <i>locname.</i></dd> 
<dt><b>-o name</b></dt> 
<dd>Set output file name.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message.</dd>
</dl> <h2>AUTHOR</h2>
<p>mglconv was written by Alexey Balakin, http://mathgl.sourceforge.net/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mglview/">mglview</a></b>(1), <b><a href="/docs/linux/man/5-mgl/">mgl</a></b>(5)</p>
