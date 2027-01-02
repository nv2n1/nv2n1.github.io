---
title: "unitconv(1)"
name: "unitconv"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unitconv/"
description: "unitconv – simple energy and length units converter"
---

<p>unitconv – simple energy and length units converter</p>
 <h2>SYNOPSIS</h2>
<pre><code>unitconv [unit] value
unitconv [unit] expression</code></pre><h2>DESCRIPTION</h2>
<p><b>unitconv</b> is a simple energy and length units converter (written in Tcl). It is a utility program of <b>xcrysden</b> package (<i>http://www.xcrysden.org/</i>).</p>
 <h2>ENERGY UNITS</h2>
<p>The following <b>energy units</b> are supported. The following list contain the &quot;<i>unit</i> -- description&quot; pairs, where the <i>unit</i> is to be specified on the command line.</p>

<dl> 
<dt><b>au</b> -- Hartree</dt> 
 
<dt><b>ry</b> -- Rydberg</dt> 
 
<dt><b>ev</b> -- eV (electron volt)</dt> 
 
<dt><b>kjm</b> -- kJ/mol</dt> 
 
<dt><b>kj</b> -- kJ</dt> 
 
<dt><b>kcalm</b> -- kcal/mol</dt> 
 
<dt><b>kcal</b> -- kcal</dt> 

</dl> <h2>LENGTH UNITS</h2>
<p>The following <b>length units</b> are supported (usage as above):</p>

<dl> 
<dt><b>angs</b> -- Angstrom</dt> 
 
<dt><b>bohr</b> -- Bohr radius</dt> 
 
<dt><b>m</b> -- meter</dt> 

</dl> <h2>EXAMPLES</h2>
<p>Convert a value from eV to other energy units:</p>
<p><b>unitconv ev 3.25</b></p>
<p>Calculate an expression (values in Rydberg unit) and convert to other energy units (note that expression must be quoted):</p>
<p><b>unitconv ry &quot;-103.134567 - (-240.691356 - -2*17.543471)/2&quot;</b></p>
<p>In expression also mathematical functions available in <b>tclsh</b> can be used.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996--2012 Anton Kokalj</p>

<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
