---
title: "r.buildvrt(1)"
name: "r-buildvrt"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-buildvrt/"
description: "r.buildvrt – Build a VRT (Virtual Raster) from the list of input raster maps."
---

<p><i></i><b>r.buildvrt</b> - Build a VRT (Virtual Raster) from the list of input raster maps.</p> <h2>KEYWORDS</h2>
<p>raster, mosaic, virtual raster</p> <h2>SYNOPSIS</h2>
<p>r.buildvrt r.buildvrt --help r.buildvrt [input=name[,name,...]] [file=name] output=name [title=phrase] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster files</dd> 
<dt><b>file</b>=<i>name</i></dt> 
<dd>Input file with one raster map name per line</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Title for resultant raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.buildvrt</i> builds a virtual raster (VRT) that is a mosaic of the list of input raster maps. The purpose of such a VRT is to provide fast access to small subsets of the VRT, also with multiple simultaneous read requests.</p> <h2>NOTES</h2>
<p><i>r.buildvrt</i> creates a list of raster maps that can be located in different mapsets. The output is a read-only link to the original raster maps which is only valid if the original raster maps remain in the originally indicated mapset. A VRT can also be built from raster maps registered with <i>r.external</i>. However, GRASS VRTs built from external registered data (see below) are known to have performance issues.</p>
<p>Reading the whole VRT is slower than reading the equivalent single raster map. Only reading small parts of the VRT provides a performance benefit.</p>
<p>A GRASS virtual raster can be regarded as a simplified version of GDAL’s virtual raster format. The GRASS equivalent is simpler because issues like nodata, projection, resolution, resampling, masking are already handled by native GRASS raster routines.</p> <h2>EXAMPLES</h2> <h3>VRT from a DEM in the North Carolina sample dataset</h3>
<p>In this exercise a low resolution DEM is resampled to a high resolution DEM. This is subsequently cut into small tiles and from that a virtual tile mosaik is created: <br/>
</p>
<pre># set the computational region to elevation map
g.region raster=elev_state_500m -p
# enforce higher resolution
g.region res=50 -p
# resample the 500 meter DEM to 50 meter resolution
r.resamp.interp input=elev_state_500m output=elev_state_50m method=bilinear
# create tiles from resulting large 50 m elevation map
r.tile input=elev_state_50m output=elev_state_50m_tile_ width=1000 height=1000 overlap=0
# for convenience, dump list of tile names to a file
g.list type=raster pattern=elev_state_50m_tile_* output=tilelist.csv
# build a mosaik as VRT from tile list
r.buildvrt file=tilelist.csv output=elev_state_50m_vrt
</pre> <h2>KNOWN ISSUES</h2>
<p>Users may experience significant performance degradation with virtual rasters built with <i>r.buildvrt</i> over GDAL-linked (<i>r.external</i>) raster maps, especially on slower file systems with latency like NFS. Performance degradation may also occur on local file systems, but is usually less severe. For such use cases consider using the GRASS addon r.buildvrt.gdal or building GDAL VRTs, e.g. with <i>gdalbuildvrt</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.tile,</i> <i>r.patch,</i> <i>r.external</i> <i>r.buildvrt.gdal</i> <i></i></p>
<p>The equivalent GDAL utility <i></i> <i>gdalbuildvrt</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Metz <br/> Sponsored by mundialis</p> <h2>SOURCE CODE</h2>
<p>Available at: r.buildvrt source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
