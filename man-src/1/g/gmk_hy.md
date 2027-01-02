---
title: "gmk_hy(1)"
name: "gmk_hy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmk_hy/"
description: "gmk_hy, gmk_m2, gmk_m3, gmk_ub2 – create source graphs"
---

<p><b>gmk_hy, gmk_m2, gmk_m3, gmk_ub2 </b>- create source graphs <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>gmk_hy [options] dim [ofile]
gmk_m2 [options] [-g?cfile] dimX dimY [ofile]
gmk_m3 [options] [-g?cfile] dimX dimY dimZ [ofile]
gmk_ub2 [options] dim</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gmk_</b>* programs create source graph files for some common, regular topologies.</p>
<p><b>gmk_hy</b> creates a hypercube of dimension <i>dim</i>.</p>
<p><b>gmk_m2</b> creates a 2D regular grid of dimensions <i>dimX</i> and <i>dimY</i>.</p>
<p><b>gmk_m3</b> creates a 3D regular grid of dimensions <i>dimX</i>, <i>dimY</i> and <i>dimZ</i>.</p>
<p><b>gmk_ub2</b> creates an unoriented de Bruijn graph of dimension <i>dim</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-b</b> base</b></dt> 
<dd>For <b>gmk_m2</b> and <b>gmk_m3</b> only. Output graphs with base value set to base. Default value is 0.</dd> 
<dt><b><b>-e</b></b></dt> 
<dd>For <b>gmk_m2</b> only. Build a 8-neighbor grid rather than a 4-neighbor grid.</dd> 
<dt><b><b>-g</b>?<i>cfile</i></b></dt> 
<dd>For <b>gmk_m2</b> and <b>gmk_m3</b> only. Output graph vertex coordinates (that is, geometry data to be used by <b>gout</b>(1)) in file <i>cfile</i>.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-t</b></b></dt> 
<dd>For <b>gmk_m2</b> and <b>gmk_m3</b> only. Create torus graphs, that is, graphs such that there exist loop edges between vertices of rank 0 and (<i>dim</i>-1) in every dimension.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a 5x7 grid along with its geometry:</p>

<pre>    $ gmk_m2 5 7 -g/tmp/m5x7.xyz /tmp/m5x7.grf
</pre> <h2>SEE ALSO</h2>
<p><b>gbase</b>(1), <b>gmk_msh</b>(1), <b>gtst</b>(1), <b>gmap</b>(1), <b>gord</b>(1), <b>gout</b>(1), <b>amk_grf</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
