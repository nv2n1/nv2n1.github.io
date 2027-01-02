---
title: "vnl-make-matrix(1)"
name: "vnl-make-matrix"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vnl-make-matrix/"
description: "vnl-make-matrix – create a matrix from a one-point-per-record vnlog"
---

<p>vnl-make-matrix – create a matrix from a one-point-per-record vnlog</p> <h2>SYNOPSIS</h2>
<pre><code> $ cat /tmp/dat.vnl
 # i j x
 0 0 1
 0 1 2
 0 2 3
 1 0 4
 1 1 5
 1 2 6
 2 0 7
 2 1 8
 2 2 9
 3 0 10
 3 1 11
 3 2 12
 $ &lt;/tmp/dat.vnl vnl-filter -p i,x | vnl-make-matrix --outdir /tmp --prefix test_
 Writing to '/tmp/test_x.matrix'
 $ cat /tmp/test_x.matrix
 1 2 3
 4 5 6
 7 8 9
 10 11 12</code></pre><h2>DESCRIPTION</h2>
<p>Vnlog represents each &quot;data item&quot; as a line of text. This is very often what one wants, but at times it isn't. One example of this is matrix data: we want each line to contain a whole row of a matrix. This script exists for convenience, to bridge this gap.</p>
<p>The input is an vnlog, coming in on STDIN and/or in files given on the commandline. This vnlog must have at least two fields: the least-significant (slowest-changing) index of each point (must be the <i>first</i> field), and as many value fields as desired. These points must be written out in order, and it is assumed that all entries in the matrix are specified. The output is a set of (non-vnlog) matrix files in the directory given in the &quot;--outdir&quot; argument. These files are named &quot;PREFIX_XXX.matrix&quot; where &quot;PREFIX&quot; comes from --prefix (or empty) and &quot;XXX&quot; is the field name. These matrices can be loaded into any analysis tool (numpy for instance), or plotted directly with gnuplot:</p>

<pre> set size ratio -1
 plot &quot;/tmp/test_x.matrix&quot; matrix with image
 pause -1
</pre> <h2>REPOSITORY</h2>
<p>https://github.com/dkogan/vnlog/</p> <h2>AUTHOR</h2>
<p>Dima Kogan &quot;&lt;dima@secretsauce.net&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2016 California Institute of Technology.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU Lesser General Public License as published by the Free Software Foundation; either version 2.1 of the License, or (at your option) any later version.</p>
