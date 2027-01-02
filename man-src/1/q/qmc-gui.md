---
title: "qmc-gui(1)"
name: "qmc-gui"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qmc-gui/"
description: "QMC: – simplification tool (by using the Quine – McClusky process)"
---

<p>QMC: – simplification tool (by using the Quine - McClusky process)</p> <h2>SYNOPSIS</h2>
<pre><code>qmc [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p>Simplification tool by using the Quine - McClusky process.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b>, <b>--avoidast</b></dt> 
<dd>avoid astericks at the output</dd>
</dl>
<p><b>-d</b>, <b>--describesyntax</b> descibe the syntax for the EQU</p>
<dl> 
<dt><b>-g</b>, <b>--gettable</b></dt> 
<dd>get boolean table</dd> 
<dt><b>-G</b> <b>--gethtmltable</b></dt> 
<dd>get boolean table as HTML output</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-p</b>, <b>--prompt</b></dt> 
<dd>prompt for equation</dd> 
<dt><b>-s</b>, <b>--source</b> EQU</dt> 
<dd>set one side of the equation</dd> 
<dt><b>-t</b>, <b>--table</b></dt> 
<dd>set boolean table</dd> 
<dt><b>-T</b>, <b>--time</b></dt> 
<dd>display used time</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print progress</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>A few samples:</h3>
<dl> 
 
<dd>qmc <b>-s</b> &quot;/[a+b]*[/b*c]&quot; qmc <b>-g</b> <b>-s</b> &quot;x + //y * [ z + /z * y ] * 1&quot; qmc <b>-T</b> <b>-s</b> &quot;a*/b+c+d+e*/c+f*e&quot; qmc <b>-p</b></dd> 
 
<dd>(symbols are recognized as single char's)</dd>
</dl>
<p>Project Home: http://qmc.pollaknet.at <br/> Please report bugs to &lt;thomas@pollaknet.at&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000 Thomas Pollak</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
