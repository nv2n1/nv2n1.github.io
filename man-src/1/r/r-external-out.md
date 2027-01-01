---
title: "r.external.out(1)"
name: "r-external-out"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-external-out/"
description: "r.external.out – Redirects raster output to file utilizing GDAL library rather than storing in GRASS raster format."
---

<p><i></i><b>r.external.out</b> - Redirects raster output to file utilizing GDAL library rather than storing in GRASS raster format.</p> <h2>KEYWORDS</h2>
<p>raster, export, output, external</p> <h2>SYNOPSIS</h2>
<p>r.external.out r.external.out --help r.external.out [-frp] directory=path [extension=string] format=string [options=string[,string,...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>List supported formats and exit</dd> 
<dt><b>-r</b></dt> 
<dd>Cease using GDAL and revert to native output</dd> 
<dt><b>-p</b></dt> 
<dd>Print current status</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>directory</b>=<i>path</i> <b>[required]</b></dt> 
<dd>Name of output directory</dd> 
<dt><b>extension</b>=<i>string</i></dt> 
<dd>Extension for output files</dd> 
<dt><b>format</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Format of output files <br/> Options: <i>GTiff, COG, VRT, NITF, HFA, AAIGrid, DTED, PNG, JPEG, MEM, GIF, FITS, BMP, PCIDSK, PCRaster, ILWIS, SRTMHGT, Leveller, Terragen, netCDF, HDF4Image, ISIS3, PDS4, VICAR, ERS, JP2OpenJPEG, GRIB, RMF, WMS, RST, GSAG, GSBG, GS7BG, KMLSUPEROVERLAY, WEBP, PDF, MBTiles, CALS, WMTS, MRF, PNM, BT, LCP, GTX, KRO, ROI_PAC, RRASTER, BAG, S102, S104, S111, NWT_GRD, PostGISRaster, SAGA, XYZ, HF2, ZMap, SIGDEM, AVIF, HEIF, JPEGXL, GPKG, OpenFileGDB, NGW, ENVI, EHdr, ISCE, Zarr, MiraMonRaster</i></dd> 
<dt><b>options</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Creation options</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.external.out</i> instructs GRASS to write subsequently generated raster maps as data files (e.g. GeoTIFF) using GDAL instead of storing them in GRASS raster format in the current mapset.</p>
<p>Any new raster map is immediately written out through GDAL as a file.</p> <h2>NOTES</h2>
<p>A relative directory path (parameter <i>directory</i>) is interpreted relative to the current mapset directory, not the current directory where the command was launched. An unspecified or empty directory (which will occur if the user passes a simple filename for <i>output</i>) results in the output file being placed in the &quot;gdal/&quot; subdirectory of the current mapset directory.</p> <h2>EXAMPLES</h2> <h3>Storing results from raster data analysis directly as GeoTIFF</h3>
<p>The module <i>r.external.out</i> is used to write out processing results directly in GeoTIFF format (any GDAL supported format can be used here): <br/>
</p>
<pre># define output directory for files resulting from GRASS calculation(s)
# and target format:
mkdir $HOME/gisoutput/
# hint: the create options are not mandatory
r.external.out directory=$HOME/gisoutput/ format=&quot;GTiff&quot; option=&quot;BIGTIFF=YES,COMPRESS=DEFLATE&quot;
# prepare sample analysis
g.region raster=elevation -p
# perform GRASS calculation (here: filter by height, write &gt; 120m, NULL otherwise)
# this will store the output map directly as GeoTIFF, so we use .tif extension:
r.mapcalc &quot;elev_filt.tif = if(elevation &gt; 120.0, elevation, null() )&quot;
# ...the &quot;elev_filt.tif&quot; is immediately written.
# cease GDAL output connection and turn back to write out GRASS raster files:
r.external.out -r
# verify resulting file
gdalinfo $HOME/gisoutput/elev_filt.tif
</pre> <h3>Complete workflow using only external geodata while processing in GRASS</h3>
<p>The module <i>r.external.out</i> can be used along with <i>r.external</i> to process external geodata in GRASS while writing out the results directly in GeoTIFF: <br/>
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
<p><i></i> <i>r.in.gdal,</i> <i>r.out.gdal,</i> <i>r.external</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.external.out source code (history)</p>
<p>Latest change: Thursday Dec 04 09:43:11 2025 in commit: 8b4d7c3e310ec3122a5e870e724c50bd716f9513</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
