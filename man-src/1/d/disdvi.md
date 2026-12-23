---

title: "disdvi(1)"
name: "disdvi"
section: "1"
letter: "d"
url: "/docs/linux/man/1-disdvi/"
description: "disdvi – `disassemble' a (p)TeX or XeTeX DVI file"
---

<p>disdvi – `disassemble' a (p)TeX or XeTeX DVI file</p> <h2>SYNOPSIS</h2>
<pre><code>disdvi [-p][-u][-Eenc]
    [dvi_file[.dvi]]
  
  disdvi -x [xdv_file[.xdv]]
  
  disdvi -h</code></pre><h2>DESCRIPTION</h2>
<p><i>disdvi</i> interprets the contents of <i>dvi_file</i> or <i>xdv_file</i> printing the DVI commands and text in a human-readable ASCII/multibyte format on the standard output.</p>
<p><b>Options:</b></p>
<dl> 
<dt><b>-p</b></dt> 
<dd>Handle ASCII pTeX dvi file.</dd> 
<dt><b>-u</b></dt> 
<dd>Handle upTeX dvi file.</dd> 
<dt><b>-Eenc</b></dt> 
<dd>Set output multibyte encoding. The enc argument 'e', 's', 'j', and 'u' denotes EUC-JP, Shift_JIS, ISO-2022-JP, and UTF-8, respectively.</dd> 
<dt><b>-x</b></dt> 
<dd>Handle XeTeX xdv file.</dd> 
<dt><b>-h</b></dt> 
<dd>Show a help massage and exit successfully.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvi2tty/">dvi2tty</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Marcel J.E. Mol, Delft University of Technology, The Netherlands <br/> marcel@mesa.nl, MESA Consulting</p>
