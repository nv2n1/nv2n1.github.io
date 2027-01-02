---
title: "dxfsphere(1)"
name: "dxfsphere"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dxfsphere/"
description: "dxfsphere – generate a triangle mesh approximating a sphere by recursive subdivision in .dxf format using libdime"
---

<p>dxfsphere – generate a triangle mesh approximating a sphere by recursive subdivision in .dxf format using libdime</p> <h2>SYNOPSIS</h2>
<pre><code>dxfsphere [-c] [-t] [-i] [-o outfile] level</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>dxfsphere</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in the GNU Info format; see below.</p>
<p><b>dxfsphere</b> is a program that <br/> generate a triangle mesh approximating a sphere by <br/> recursive subdivision. First approximation is an platonic <br/> solid; each level of refinement increases the number of <br/> triangles by a factor of 4.</p>
<p> <br/> Level 3 (128 triangles for an octahedron) is a good tradeoff if <br/> gouraud shading is used to render the database.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>level</b></dt> 
<dd>level is an integer &gt;= 1 setting the recursion level (default 1).</dd> 
<dt><b>-c,</b></dt> 
<dd>causes triangles to be generated with vertices in counterclockwise <br/> order as viewed from the outside in a RHS coordinate system. <br/> The default is clockwise order.</dd> 
<dt><b>-t,</b></dt> 
<dd>starts with a tetrahedron instead of an octahedron</dd> 
<dt><b>-i,</b></dt> 
<dd>starts with a icosahedron instead of an octahedron</dd> 
<dt><b>-o,</b></dt> 
<dd>outfile (default is stdout)</dd> 
<dt><b>-h,</b></dt> 
<dd>Show useage.</dd>
</dl> <h2>SEE ALSO</h2>
<p>files in: <b>/usr/share/doc/libdime/,</b> <b>/usr/share/doc/libdime-dev/.</b> <br/> The programs are documented fully by <i>http://www.coin3d.org/lib/dime/</i>, available via the Internet.</p> <h2>AUTHOR</h2>
<p>This manual page was written by A. Maitland Bottoms &lt;bottoms@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
