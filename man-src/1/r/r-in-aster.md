---
title: "r.in.aster(1)"
name: "r-in-aster"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-aster/"
description: "r.in.aster – Georeference, rectify, and import Terra-ASTER imagery and relative DEMs using gdalwarp."
---

<p><i></i><b>r.in.aster</b> - Georeference, rectify, and import Terra-ASTER imagery and relative DEMs using gdalwarp.</p> <h2>KEYWORDS</h2>
<p>raster, import, imagery, ASTER, elevation</p> <h2>SYNOPSIS</h2>
<p>r.in.aster r.in.aster --help r.in.aster input=name proctype=string band=string output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input ASTER image</dd> 
<dt><b>proctype</b>=<i>string</i> <b>[required]</b></dt> 
<dd>ASTER imagery processing type (Level 1A, Level 1B, or relative DEM) <br/> Options: <i>L1A, L1B, L1T, DEM</i> <br/> Default: <i>L1B</i></dd> 
<dt><b>band</b>=<i>string</i> <b>[required]</b></dt> 
<dd>List L1A L1B or L1T band to translate (1,2,3n,...), or enter ’all’ to translate all bands <br/> Default: <i>all</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Base name for output raster map (band number will be appended to base name)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.in.aster</i> rectifies, georeferences, and imports Terra-ASTER imagery to current project using gdalwarp, hdf 4, and r.in.gdal, using projection parameters from g.proj. It can import Level 1A, Level 1B, their relative DEM products, and Level 1T.</p>
<p>The program may be run interactively or non-interactively from the command line. In either case, the user must specify an <b>input</b> *.hdf file name, the <b>type</b> of processing used, the image <b>band</b> to import, and an <b>output</b> GRASS raster map name.</p>
<p>The <b>type</b> parameter can take values of L1A, L1B, L1T or DEM.</p>
<p>The <b>band</b> parameter can take values of 1, 2, 3n, 3b, 4-14</p> <h2>NOTES</h2>
<p><i>r.in.aster</i> requires GDAL library to be in the user’s path and the hdf 4 driver to be installed. The GDAL library must be compiled with hdf support.</p> <h2>AUTHORS</h2>
<p>Michael Barton, Arizona State University and Paul Kelly</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.aster source code (history)</p>
<p>Latest change: Thursday May 22 03:42:15 2025 in commit: 370bcb0490b421ac90b2dbe5766af9512cb08f92</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
