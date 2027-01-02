---
title: "pwi2xsf(1)"
name: "pwi2xsf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pwi2xsf/"
description: "pwi2xsf – convert the pw.x input file to XSF format"
---

<p>pwi2xsf – convert the pw.x input file to XSF format</p>
 <h2>SYNOPSIS</h2>
<pre><code>pwi2xsf [-r] file</code></pre><h2>DESCRIPTION</h2>
<p><b>pwi2xsf</b> extracts the atomic structure from <b>pw.x</b> or <b>neb.x</b> input file and prints the XSF formatted structure data to standard output. It is a utility program of <b>xcrysden</b> package (<i>http://www.xcrysden.org/</i>) and XSF is the native <b>xcrysden</b> <b>structure format</b> (<i>http://www.xcrysden.org/doc/XSF.html</i>).</p>
<p>If <i>file</i> is specified as &quot;-&quot; then standard input is read.</p>
 <h2>OPTION</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>For old <b>pw.x</b> versions &lt; 1.2 one must spefify the <i>ityp</i>--&gt;<i>nat</i> conversion and the corresponding data are written to file <i>nuclei.charges</i>. The <b>-r</b> flag deletes this file as to force new <i>ityp</i>--&gt;<i>nat</i> specification.  </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996--2019 Anton Kokalj</p>

<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
