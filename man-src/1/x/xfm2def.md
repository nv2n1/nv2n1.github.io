---
title: "xfm2def(1)"
name: "xfm2def"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfm2def/"
description: "xfm2def – convert a MNI transform file to a deformation volume"
---

<p>xfm2def – convert a MNI transform file to a deformation volume</p>
 <h2>SYNOPSIS</h2>
<pre><code>xfm2def [options] input.xfm def_vol.mnc</code></pre><h2>DESCRIPTION</h2>
<p><i>xfm2def</i> takes an input transform <i>input.xfm</i> that can consist of a series of concatenated transforms in a single xfm file and converts this into a single deformation volume that is output as <i>def_vol.mnc</i>. Note that the output is not a transform file itself, you can then make use of this volume in a MINC transform by creating an .xfm file as such:</p>
<p> <br/> MNI Transform File</p>
<p> <br/> Transform_Type = Grid_Transform; <br/> Displacement_Volume = def_vol.mnc;</p>
<p>The output resolution and sampling of the deformation grid must be specified or a default size will be used. (100x100x100 1mm steps centred around the origin).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Print out extra progress information while running.</dd> 
<dt><b>-clobber</b></dt> 
<dd>Overwrite any existing output file</dd> 
<dt><b>-xnelements</b> <i>nx</i></dt> 
<dd>Number of elements along the xspace dimension.</dd> 
<dt><b>-ynelements</b> <i>ny</i></dt> 
<dd>Number of elements along the yspace dimension.</dd> 
<dt><b>-znelements</b> <i>nz</i></dt> 
<dd>Number of elements along the zspace dimension.</dd> 
<dt><b>-xstep</b> <i>xstep</i></dt> 
<dd>Step between voxels along the xspace dimension.</dd> 
<dt><b>-ystep</b> <i>ystep</i></dt> 
<dd>Step between voxels along the yspace dimension.</dd> 
<dt><b>-zstep</b> <i>zstep</i></dt> 
<dd>Step between voxels along the zspace dimension.</dd> 
<dt><b>-xstart</b> <i>xstart</i></dt> 
<dd>Position of centre of first voxel along the xspace dimension.</dd> 
<dt><b>-ystart</b> <i>ystart</i></dt> 
<dd>Position of centre of first voxel along the yspace dimension.</dd> 
<dt><b>-zstart</b> <i>zstart</i></dt> 
<dd>Position of centre of first voxel along the zspace dimension.</dd> 
<dt><b>-xdircos</b> <i>x1 x2 x3</i></dt> 
<dd>Direction cosines for the xspace dimension.</dd> 
<dt><b>-ydircos</b> <i>y1 y2 y3</i></dt> 
<dd>Direction cosines for the yspace dimension.</dd> 
<dt><b>-zdircos</b> <i>z1 z2 z3</i></dt> 
<dd>Direction cosines for the zspace dimension.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andrew Janke</p>
 <h2>COPYRIGHTS</h2>
<p>Copyright © 2010 Andrew Janke - a.janke@gmail.com</p>
