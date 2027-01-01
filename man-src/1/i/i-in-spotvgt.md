---
title: "i.in.spotvgt(1)"
name: "i-in-spotvgt"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-in-spotvgt/"
description: "i.in.spotvgt – Imports SPOT VGT NDVI data into a raster map."
---

<p><i></i><b>i.in.spotvgt</b> - Imports SPOT VGT NDVI data into a raster map.</p> <h2>KEYWORDS</h2>
<p>imagery, import, NDVI, SPOT</p> <h2>SYNOPSIS</h2>
<p>i.in.spotvgt i.in.spotvgt --help i.in.spotvgt [-a] input=name [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Also import quality map (SM status map layer) and filter NDVI map</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input SPOT VGT NDVI HDF file</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.in.spotvgt</i> imports SPOT Vegetation (1km, global) NDVI data sets. After import the digital numbers (DN) are remapped to VEGETATION NDVI values and the NDVI color table is applied. The imported DN map is removed after remapping.</p>
<p>Apparently missing raster cells due to bad pixel quality are reconstructed by the SPOT operating team in the NDVI file. The differences between the filtered (-a flag) and raw NDVI map should be compared.</p> <h2>NOTES</h2>
<p>The SPOT VGT files are delivered in HDF4 (Hierarchical Data Format Release 4) format. It is required to have the GDAL libraries installed with HDF4 support.</p> <h2>EXAMPLE</h2> <h3>Export of entire world SPOT VGT maps</h3>
<p>When working with SPOT VGT with entire world extent, it is recommended to zoom to <i>w=180W</i> and <i>e=180E</i> instead of using the map extent for map export. These entire world SPOT VGT data are exceeding -180.0 degree which can lead to unhelpful large East-West coordinates in the exported file. It is also recommended to then use an export command which respects the user settings. Example: <br/>
</p>
<pre># import:
i.in.spotvgt 0001_NDV.HDF
# export:
g.region w=180W e=180E n=75:00:16.071429N s=56:00:16.069919S res=0:00:32.142857 -p
r.out.gdal 0001_NDV format=GTiff out=spotndvi.tif
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.in.gdal,</i> <i>r.out.gdal</i> <i></i></p> <h2>REFERENCES</h2>
<p>SPOT Vegetation (1km, global) NDVI data set server <br/> SPOT Vegetation FAQ <br/> 1.13 How must I read the 8 bits of the status map? - Quality map</p> <h2>AUTHOR</h2>
<p>Markus Neteler</p> <h2>SOURCE CODE</h2>
<p>Available at: i.in.spotvgt source code (history)</p>
<p>Latest change: Thursday Aug 21 17:49:43 2025 in commit: f81f4c83c0abe31a2d8ecea1b15975c51551c86f</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
