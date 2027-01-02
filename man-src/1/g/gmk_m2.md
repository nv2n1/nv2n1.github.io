---
title: "gmk_m2(1)"
name: "gmk_m2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmk_m2/"
description: "gmk_m2, gmk_m3 – create 2D and 3D grid source graphs"
---

<p><b>gmk_m2, gmk_m3 </b>- create 2D and 3D grid source graphs <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gmk_m2 [options] [-b?bval] [-g?cfile] [-t] [-y] dimX dimY [ofile]
gmk_m3 [options] [-b?bval] [-g?cfile] [-t] [-y] dimX dimY dimZ [ofile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gmk_</b>* programs create source graph files for some common, regular topologies.</p>
<p><b>gmk_m2</b> creates a 2D regular grid graph of <i>dimX</i> times <i>dimY</i> vertices, such that vertex (i,j) is connected to vertices (i,j-1), (i-1,j), (i+1,j) and (i,j+1), if they exist. If the <b>-e</b> option is set, it is additionally connected to vertices (i-1,j-1), (i+1,j-1), (i-1,j+1) and (i+1,j+1), if they exist.</p>
<p><b>gmk_m3</b> creates a 3D regular grid graph of <i>dimX</i> times <i>dimY</i> times <i>dimZ</i> vertices, such that vertex (i,j,k) is connected to vertices (i,j,k-1), (i,j-1,k), (i-1,j,k), (i+1,j,k), (i,j+1,k) and (i,j,k+1), if they exist.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-b</b>?bval</b></dt> 
<dd>Set the base value of the graph to bval. Default base value is 0.</dd> 
<dt><b><b>-e</b></b></dt> 
<dd>Build a 8-neighbor grid rather than a 4-neighbor one (for <b>gmk_m2</b> only).</dd> 
<dt><b><b>-g</b>?<i>cfile</i></b></dt> 
<dd>Output graph vertex coordinates (that is, geometry data to be used by gout) in file <i>cfile</i>.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-t</b></b></dt> 
<dd>Builds a torus rather than a grid.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd> 
<dt><b><b>-y</b></b></dt> 
<dd>Invert y coordinate in geometry.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a 2D graph of 5x7 vertices, of base 1, along with its geometry:</p>

<pre>    $ gmk_m2 5 7 -b1 -g/tmp/m5x7.xyz /tmp/m5x7.grf
</pre> <h2>SEE ALSO</h2>
<p><b>gtst</b>(1), <b>gout</b>(1), <b>gmap</b>(1), <b>gord</b>(1), <b>gpart</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
