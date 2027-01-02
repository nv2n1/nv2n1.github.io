---
title: "mincblob(1)"
name: "mincblob"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mincblob/"
description: "mincblob – calculate blobs from minc deformation grids"
---

<p>mincblob – calculate blobs from minc deformation grids</p>
 <h2>SYNOPSIS</h2>
<pre><code>mincblob [&lt;options&gt;] &lt;in1&gt;.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>mincblob</i> will calculate simple statistical metrics of a minc deformation grid file related to local volume change. The input deformation grid files are typically produced by minctracc.</p>
<p>There are currently 4 deformation grid metrics to choose from: trace, determinant, translation and magnitude. The first two relate to different estimates of local volume change the third is a measure of how consistent movement is in a direction but without a local change in volume. The last calcuates the magnitude of the local deformation vector. These metrics are all calculated with respect to a vectors immediate neighbours. No smoothing of the field is performed as part of this calculation so if a smooth results is desired input grid files should be first smoothed or blurred.</p>
 <h2>OPTIONS</h2>
<p>Note that options can be specified in abbreviated form (as long as they are unique) and can be given anywhere on the command line.</p>
 <h2>General options</h2>
<dl> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite an existing file.</dd> 
<dt><b>-noclobber</b></dt> 
<dd>Don't overwrite an existing file (default).</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out extra information (more than the default). <p><b>-trace</b> Compute the areas within the deformation field that equate to volume increase or decrease (+ve or -ve dilation) Dilation is defined as the trace of the deformation field Thus it should range between -1..1 with -1 being compression and 1 being dilation. This measure while fast is essentially a sum of partial derivatives in all three directions.</p> </dd> 
<dt><b>-determinant</b></dt> 
<dd>This computes the same metric as -trace but with greater accuracy as the local Jacobian matrix is first estimated. The first order determinant of the Jacobian is then returned.</dd> 
<dt><b>-translation</b></dt> 
<dd>Compute the areas within the deformation field that equate to translation Translation is defined as: trans = arccos( A.B / |A|.|B| ) * e^- (|A|-|B|) Thus it should range between 0..1 with 1 being &quot;translation&quot;.</dd> 
<dt><b>-magnitude</b></dt> 
<dd>Compute the magnitude of the local deformation vector.  </dd>
</dl> <h2>Generic options for all commands:</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Janke</p>
 <h2>COPYRIGHTS</h2>
<p>Program: Copyright © 2000 by Andrew Janke</p>
<p>Man page: Copyright © 2001 by Peter Neelin</p>
