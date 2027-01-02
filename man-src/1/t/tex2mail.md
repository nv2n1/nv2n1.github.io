---
title: "tex2mail(1)"
name: "tex2mail"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tex2mail/"
description: "tex2mail – TeX to ascii math prettyprinter"
---

<p>tex2mail – TeX to ascii math prettyprinter</p> <h2>SYNOPSIS</h2>
<pre><code>tex2mail [-linelength= length] [-maxdef= number] [-debug= number] [-by_par= number] [-TeX] [-ragged] [-noindent]</code></pre><h2>DESCRIPTION</h2>
<p>Filter converting TeX or LaTeX math formulae to ASCII art. tex2mail is used by the PARI-GP calculator for output method <i>external prettyprint .</i> Under gp, prettyprint mode can be set by <b>default(output, 3)</b> (or \o3). By default, this switches gp main output to TeX format, filtered by</p>

<p>tex2mail -TeX -noindent -ragged -by_par</p>
<p>Flags passed to tex2mail can be modified via the <i>prettyprinter</i> default in gp.</p>
 <h2>OPTIONS</h2>
<p>The following command line options are available:</p>
<dl> 
<dt><b>-linelength=length</b></dt> 
<dd>Wrap text at this column.</dd> 
<dt><b>-maxdef=number</b></dt> 
<dd>definition loops: croak if more than maxdef substitutions in a given paragraph.</dd> 
<dt><b>-debug=debuglevel</b></dt> 
<dd>output debugging messages.</dd> 
<dt><b>-by_par</b></dt> 
<dd>Expect each paragraph to be terminated by *exactly* 2 &quot;\n&quot;, and do not print an extra &quot;\n&quot; between paragraphs.</dd> 
<dt><b>-TeX</b></dt> 
<dd>Assume input formulae are in plain TeX format.</dd> 
<dt><b>-ragged</b></dt> 
<dd>leave right ragged.</dd> 
<dt><b>-noindent</b></dt> 
<dd>assume \noindent everywhere.</dd>
</dl> <h2>BUGS</h2><p> % at the end of a line followed by \n\n is recognized as end of paragraph</p> <h2>AUTHOR</h2>
<p>Ilya Zakharevitch</p>
 <h2>SEE ALSO</h2>
<p><i>gp</i>(1), <i><a href="/docs/linux/man/1-tex/">tex</a></i>(1),</p>
 <h2>COPYING</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
