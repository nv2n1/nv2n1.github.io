---
title: "gfs2oogl2D(1)"
name: "gfs2oogl2d"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfs2oogl2d/"
description: "gfs2oogl2D, gfs2oogl3D – converts a Gerris simulation file to other (graphical) formats."
---

<p>gfs2oogl2D, gfs2oogl3D – converts a Gerris simulation file to other (graphical) formats.</p>
 <h2>SYNOPSIS</h2>
<pre><code>gfs2oogl [OPTION]&lt;GFS_FILE</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>gfs2oogl</b> command.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>

<dl> 
<dt><b>-u V, --iso=V</b></dt> 
<dd>Outputs a GTS file isosurface for value V the variable needs to be specified using -c.</dd> 
<dt><b>-f D, --stream=D</b></dt> 
<dd>Draw evenly-spaced streamlines (D is the spacing).</dd> 
<dt><b>-I M, --dmin=M</b></dt> 
<dd>Controls length of evenly-spaced streamlines default is 0.5.</dd> 
<dt><b>-O M, --maxcost=M</b></dt> 
<dd>Controls compression of streamlines (default is 2e-7).</dd> 
<dt><b>-b x,.., --box=x,y,..</b></dt> 
<dd>Specify bounding box for streamline calculation.</dd> 
<dt><b>-j, --closed</b></dt> 
<dd>Outputs only closed streamlines.</dd> 
<dt><b>-p F, --profile=F</b></dt> 
<dd>Output list of values for coordinates defined in F.</dd> 
<dt><b>-o, --mixed</b></dt> 
<dd>Output text values in mixed cells only.</dd> 
<dt><b>-L L, --level=L</b></dt> 
<dd>Use cells at level L only.</dd> 
<dt><b>-i, --reinit</b></dt> 
<dd>Reinitializes refinement and solid fractions.</dd> 
<dt><b>-e, --merged</b></dt> 
<dd>Draw boundaries of merged cells.</dd> 
<dt><b>-S, --squares</b></dt> 
<dd>Draw (colored) squares.</dd> 
<dt><b>-g, --gnuplot</b></dt> 
<dd>Output gnuplot data.</dd> 
<dt><b>-x VAL, --sx=VAL</b></dt> 
<dd>outputs a GTS surface, cross section for x = VAL of the scalar variable.</dd> 
<dt><b>-y VAL, --sy=VAL</b></dt> 
<dd>outputs a GTS surface, cross section for y = VAL of the scalar variable.</dd> 
<dt><b>-z VAL, --sz=VAL</b></dt> 
<dd>outputs a GTS surface, cross section for z = VAL of the scalar variable.</dd> 
<dt><b>-s S, --surface=S</b></dt> 
<dd>outputs the surface defined by file S (or the solid surface is S is equal to `solid').</dd> 
<dt><b>-V S, --vector=S</b></dt> 
<dd>output an OOGL representation of the velocity vector field in the mixed cells.</dd> 
<dt><b>-l F, --streamlines=F</b></dt> 
<dd>draw streamlines starting from each point defined in file F.</dd> 
<dt><b>-C F, --cylinder=F</b></dt> 
<dd>draw stream cylinders starting from each point defined in file F.</dd> 
<dt><b>-R F, --ribbon=F</b></dt> 
<dd>draw stream ribbons starting from each point defined in file F.</dd> 
<dt><b>-r</b></dt> 
<dd>refines the solid surface according to the local resolution.</dd> 
<dt><b>-c V, --color=V</b></dt> 
<dd>color surfaces, streamlines etc... according to the.</dd> 
<dt><b>-m V, --min=V</b></dt> 
<dd>set minimum scalar value to V.</dd> 
<dt><b>-M V, --max=V</b></dt> 
<dd>set maximum scalar value to V.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>display statistics and other info.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>display the help and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>gfs2oogl was written by Stephane Popinet &lt;s.popinet@niwa.co.nz&gt;.</p>
<p>This manual page was written by Ruben Molina &lt;rmolina@udea.edu.co&gt;, for the Debian project (but may be used by others).</p>
