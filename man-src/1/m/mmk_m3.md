---
title: "mmk_m3(1)"
name: "mmk_m3"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmk_m3/"
description: "mmk_m2, mmk_m3 – create source meshes"
---

<p><b>mmk_m2, mmk_m3 </b>- create source meshes <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mmk_m2 [options] [-g?cfile] dimX dimY [ofile]
mmk_m3 [options] [-g?cfile] dimX dimY dimZ [ofile]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mmk_</b>* programs create source mesh files for some common, regular topologies.</p>
<p><b>mmk_m2</b> creates a 2D regular grid mesh of <i>dimX</i> times <i>dimY</i> elements and (<i>dimX</i>+1) times (<i>dimY</i>+1) nodes, such that element (i,j) is connected to nodes (i,j), (i,j+1), (i+1,j) and (i+1,j+1).</p>
<p><b>mmk_m3</b> creates a 3D regular grid mesh of <i>dimX</i> times <i>dimY</i> times <i>dimZ</i> elements and (<i>dimX</i>+1) times (<i>dimY</i>+1) times (<i>dimZ</i>+1) nodes, such that element (i,j,k) is connected to nodes (i,j,k), (i,j,k+1), (i,j+1,k), (i,j+1,k+1), (i+1,j,k), (i+1,j,k+1), (i+1,j+1,k) and (i+1,j+1,k+1).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-g</b>?<i>cfile</i></b></dt> 
<dd>Output graph vertex coordinates (that is, geometry data to be used by <b>gout</b>(1)) in file <i>cfile</i>.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Display some help.</dd> 
<dt><b><b>-V</b></b></dt> 
<dd>Display program version and copyright.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Create a mesh of 5x7 elements, along with its geometry:</p>

<pre>    $ mmk_m2 5 7 -g/tmp/m5x7.xyz /tmp/m5x7.msh
</pre> <h2>SEE ALSO</h2>
<p><b>mord</b>(1), <b>mtst</b>(1), <b>gmk_msh</b>(1).</p>
<p>Scotch user's manual.</p> <h2>AUTHOR</h2>
<p>Francois Pellegrini &lt;francois.pellegrini@labri.fr&gt;</p>
