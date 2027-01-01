---
title: "r.external(1)"
name: "r-external"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-external/"
description: "r.external – Links GDAL supported raster data as a pseudo GRASS raster map."
---

<p><i></i><b>r.external</b> - Links GDAL supported raster data as a pseudo GRASS raster map.</p> <h2>KEYWORDS</h2>
<p>raster, import, external</p> <h2>SYNOPSIS</h2>
<p>r.external r.external --help r.external [-fojeahvtmr] [input=name] [source=name] output=name [band=integer] [title=phrase] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>List supported formats and exit</dd> 
<dt><b>-o</b></dt> 
<dd>Override projection check (use current project’s CRS) <br/> Assume that the dataset has the same coordinate reference system as the current project</dd> 
<dt><b>-j</b></dt> 
<dd>Perform projection check only and exit</dd> 
<dt><b>-e</b></dt> 
<dd>Extend region extents based on new dataset <br/> Also updates the default region if in the PERMANENT mapset</dd> 
<dt><b>-a</b></dt> 
<dd>Auto-adjustment for lat/lon <br/> Attempt to fix small precision errors in resolution and extents</dd> 
<dt><b>-h</b></dt> 
<dd>Flip horizontally</dd> 
<dt><b>-v</b></dt> 
<dd>Flip vertically</dd> 
<dt><b>-t</b></dt> 
<dd>List available bands including band type in dataset and exit <br/> Format: band number,type,projection check</dd> 
<dt><b>-m</b></dt> 
<dd>Read data range from metadata <br/> WARNING: metadata are sometimes approximations with wrong data range</dd> 
<dt><b>-r</b></dt> 
<dd>Create fast link without data range <br/> WARNING: some modules do not work correctly without known data range</dd> 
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
<dt><b>input</b>=<i>name</i></dt> 
<dd>Name of raster file to be linked</dd> 
<dt><b>source</b>=<i>name</i></dt> 
<dd>Name of non-file GDAL data source</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>band</b>=<i>integer</i></dt> 
<dd>Band to select (default is all bands)</dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Title for resultant raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.external</i> allows a user to link a GDAL supported raster file to a binary raster map layer, from any GDAL supported raster map format, with an optional title. The file is not imported but just registered as GRASS raster map.</p> <h2>NOTES</h2>
<p>In essence, <i>r.external</i> creates a read-only link to the original dataset which is only valid if the original dataset remains at the originally indicated directory and filename.</p> <h2>NULL data handling</h2>
<p>GDAL-linked (<i>r.external</i>) maps do not have or use a NULL bitmap, hence <i>r.null</i> cannot manipulate them directly. Here NULL cells are those whose value matches the value reported by the GDALGetRasterNoDataValue() function.</p>
<p>To introduce additional NULL values to a computation based on a GDAL-linked raster, the user needs to either create a mask with with <i>r.mask</i> and then &quot;apply&quot; it using e.g. <i>r.resample</i> or <i>r.mapcalc</i>, or use <i>r.mapcalc</i> to create a copy with the appropriate categories changed to NULL (if() condition).</p> <h2>EXAMPLES</h2> <h3>RGB Orthophoto from GeoTIFF</h3>
<pre># import of all channels (each channel will become a GRASS raster map):
r.external input=/home/user/data/maps/059100.tif output=ortho
g.region raster=ortho.3 -p
d.rgb r=ortho.1 g=ortho.2 b=ortho.3
r.composite r=ortho.1 g=ortho.2 b=ortho.3 output=ortho.rgb
</pre> <h3>Processing workflow without data import and export</h3>
<p>External raster maps to be processed can be directly linked using <i>r.external</i>; likewise, results can be written out to standard raster formats with <i>r.external.out</i> (GDAL supported formats): <br/>
</p>
<pre># register GeoTIFF file to be used in current mapset:
r.external input=terra_lst1km20030314.LST_Day.tif output=modis_celsius
# define output directory for files resulting from GRASS calculation:
r.external.out directory=$HOME/gisoutput/ format=&quot;GTiff&quot;
# perform GRASS calculation (here: extract pixels &gt; 20 deg C)
# this stores the output map directly as GeoTIFF:
r.mapcalc &quot;warm.tif = if(modis_celsius &gt; 20.0, modis_celsius, null() )&quot;
# cease GDAL output connection and turn back to write GRASS raster files:
r.external.out -r
# now use the resulting file elsewhere
gdalinfo $HOME/gisoutput/warm.tif
</pre> <h2>REFERENCES</h2>
<p>GDAL Pages: https://gdal.org/</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.import,</i> <i>r.in.gdal,</i> <i>r.external.out</i> <i></i></p>
<p><i></i> <i>v.import,</i> <i>v.in.ogr,</i> <i>v.external,</i> <i>v.external.out</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.external source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
