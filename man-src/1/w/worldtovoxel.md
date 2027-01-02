---
title: "worldtovoxel(1)"
name: "worldtovoxel"
section: "1"
letter: "w"
url: "/docs/linux/man/1-worldtovoxel/"
description: "voxeltoworld – convert voxel coordinates to world coordinates"
---

<p>voxeltoworld – convert voxel coordinates to world coordinates</p>
<p>worldtovoxel - convert world coordinates to voxel coordinates</p>
 <h2>SYNOPSIS</h2>
<p>voxeltoworld filename v1 v2 v3</p><p>worldtovoxel filename x y z</p><h2>DESCRIPTION</h2>
<p>Transform coordinates of a point between voxel and world coordinate systems. The voxel coordinate system is aligned with the sampling grid of the image volume.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print summary of command-line options and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print the program's version number and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To get the start positions of all three spatial coordinate axes in world coordinates:</p>
<dl> 
 
<dd>voxeltoworld file.mnc 0 0 0  </dd>
</dl> <h2>AUTHOR</h2>
<p>Peter Neelin</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 1993 by Peter Neelin</p>
