---

title: "mglview(1)"
name: "mglview"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mglview/"
description: "mglview – Execute MathGL scripts and show in an window"
---

<p>mglview – Execute MathGL scripts and show in an window</p> <h2>SYNOPSIS</h2>
<pre><code>mglview [parameters] scriptfile</code></pre><h2>DESCRIPTION</h2>
<p><b>mglview</b> reads MGL scripts from <i>scriptfile</i> to produce plots of specified functions or data. The program will create a GUI window showing the script result. You can use <b>-</b> as file name for reading script from standard input. Another option is using *.mgld files for quick viewing 3d pictures.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-1 string</b></dt> 
<dd>Set <i>string</i> as argument $1 for script.</dd> 
<dt><b>...</b></dt> 
 
<dt><b>-9 string</b></dt> 
<dd>Set <i>string</i> as argument $9 for script.</dd> 
<dt><b>-L locname</b></dt> 
<dd>Set the locale to <i>locname.</i></dd> 
<dt><b>-h</b></dt> 
<dd>Print help message.</dd>
</dl> <h2>AUTHOR</h2>
<p>mglview was written by Alexey Balakin, http://mathgl.sourceforge.net/</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mglconv/">mglconv</a></b>(1), <b><a href="/docs/linux/man/1-udav/">udav</a></b>(1), <b><a href="/docs/linux/man/5-mgl/">mgl</a></b>(5)</p>
