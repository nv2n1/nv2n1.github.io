---
title: "pwo2xsf(1)"
name: "pwo2xsf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwo2xsf/"
description: "pwo2xsf – convert the pw.x output file to XSF format"
---

<p>pwo2xsf – convert the pw.x output file to XSF format</p>
 <h2>SYNOPSIS</h2>
<pre><code>pwo2xsf [special-option] coordinates-option [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>pwo2xsf</b> extracts atomic structures from <b>pw.x</b> output file and prints the XSF formated structure data to standard output. It is a utility program of <b>xcrysden</b> package (<i>http://www.xcrysden.org/</i>) and XSF is the native <b>xcrysden</b> <b>structure format</b> (<i>http://www.xcrysden.org/doc/XSF.html</i>).</p>
<p>If <i>file</i> is not specified then standard input is read.</p>
 <h2>SPECIAL OPTION</h2>
<dl> 
<dt><b>-r </b><i>dim</i></dt> 
<dd>Reduce periodic dimension to <i>dim</i>, i.e., <i>dim</i> = 2, 1, or 0.  </dd>
</dl> <h2>COORDINATES OPTIONS</h2>
<p>These options specify which cordinates to extract. The possibilities are:</p>

<dl> 
<dt><b>-ic </b><i>file</i></dt> 
 
<dt><b>--inicoor </b><i>file</i></dt> 
<dd>Extract the initial, that is, input ionic coordinates.  </dd> 
<dt><b>-lc </b><i>file</i></dt> 
 
<dt><b>--latestcoor </b><i>file</i></dt> 
<dd>Extract the latest printed ionic coordinates from pw.x output file.  </dd> 
<dt><b>-oc </b><i>file</i></dt> 
 
<dt><b>--optcoor </b><i>file</i></dt> 
<dd>Similar to &quot;--latestcoor&quot; but extracts just the optimized coordinates if present or else nothing.  </dd> 
<dt><b>-a </b><i>file</i></dt> 
 
<dt><b>--animxsf </b><i>file</i></dt> 
<dd>Extract the coordinates of all ionic steps as Animated-XSF.  </dd> 
<dt><b>-nc file</b></dt> 
 
<dt><b>--nebcoor PW.out</b></dt> 
<dd>Extract the coordinates and forces from the <b>PW.out</b> file of NEB (path) calculation.   </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996--2019 Anton Kokalj</p>

<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
