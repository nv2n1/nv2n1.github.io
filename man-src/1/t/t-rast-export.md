---
title: "t.rast.export(1)"
name: "t-rast-export"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-rast-export/"
description: "t.rast.export – Exports space time raster dataset."
---

<p><i></i><b>t.rast.export</b> - Exports space time raster dataset.</p> <h2>KEYWORDS</h2>
<p>temporal, export, raster, time</p> <h2>SYNOPSIS</h2>
<p>t.rast.export t.rast.export --help t.rast.export input=name output=name [directory=name] [compression=string] [format=string] [type=string] [createopt=string[,string,...]] [metaopt=string[,string,...]] [nodata=float] [where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of the input space time raster dataset</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of a space time raster dataset archive</dd> 
<dt><b>directory</b>=<i>name</i></dt> 
<dd>Path to the directory where output is written <br/> If not given, the default is the current working directory <br/> Default: <i>./</i></dd> 
<dt><b>compression</b>=<i>string</i></dt> 
<dd>Compression method of the tar archive <br/> Options: <i>no, gzip, bzip2</i> <br/> Default: <i>bzip2</i></dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>The export format of a single raster map <br/> Supported are GTiff, AAIGrid via r.out.gdal and the GRASS package format of r.pack <br/> Options: <i>GTiff, AAIGrid, pack</i> <br/> Default: <i>GTiff</i></dd> 
<dt><b>type</b>=<i>string</i></dt> 
<dd>Data type <br/> Supported only for GTiff <br/> Options: <i>Byte, Int16, UInt16, Int32, UInt32, Float32, Float64, CInt16, CInt32, CFloat32, CFloat64</i></dd> 
<dt><b>createopt</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Creation option(s) to pass to the output format driver <br/> In the form of &quot;NAME=VALUE&quot;, separate multiple entries with a comma</dd> 
<dt><b>metaopt</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Metadata key(s) and value(s) to include <br/> In the form of &quot;META-TAG=VALUE&quot;, separate multiple entries with a comma. Not supported by all output format drivers.</dd> 
<dt><b>nodata</b>=<i>float</i></dt> 
<dd>Assign a specified nodata value to output bands <br/> If given, the nodata value is always written to metadata even if there are no NULL cells in the input band (enhances output compatibility).</dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.rast.export</i> exports a space time raster dataset (strds) as a tar archive. The archive contains the raster maps either as GeoTIFF files or as GRASS binary files exported using <i>r.pack</i>. The map specific color tables are exported in case of GeoTIFF files. In addition several metadata files are created in the archive that describe the temporal layout. All time stamps are stored in the file &quot;list.txt&quot;, for each map one row. The name of the map, the start time and the end time are written. In case of a time instance, the start time is equal to the end time. The &quot;init.txt&quot; file stores the temporal type, the number of maps, the chosen export format and some other metadata. The &quot;proj.txt&quot; file stores the coordinate reference system information as a proj4 string of the project the space time raster dataset was exported from. The file &quot;readme.txt&quot; describes the file format. The output of <i>r.info</i> for each raster map in the space time dataset is stored in &quot;metadata.txt&quot;.</p>
<p>The tar archive can be compressed using the <b>compress</b> option. Gzip and bzip2 (default) are available. A <b>where</b> option can be specified, to export only a subset of the space time dataset. Archives exported with <i>t.rast.export</i> can be imported with <i>t.rast.import</i>.</p> <h2>NOTES</h2>
<p>The name of output file has to carry the suffix of the archive type, the following suffix can be used:</p> <ul> <li><b>.tar</b> in the case of <b>compress=no</b></li> <li><b>.tar.bzip2</b> in the case of <b>compress=bzip2</b></li> <li><b>.tar.gzip</b> in the case of <b>compress=gzip</b></li>
</ul> <h2>EXAMPLE</h2>
<p>In this example, all the raster maps of 2012 of &quot;tempmean_monthly&quot; will be exported: <br/>
</p>
<pre>t.rast.export input=tempmean_monthly output=tempmean_monthly.tar.bzip2 \
              where=&quot;start_time &gt;= ’2012-01-01’ and start_time &lt; ’2013-01-01’&quot;
tar xvjf precipitation_daily.tar.bzip2
2012_01_tempmean.tif
2012_01_tempmean.color
2012_02_tempmean.tif
2012_02_tempmean.color
2012_03_tempmean.tif
2012_03_tempmean.color
2012_04_tempmean.tif
2012_04_tempmean.color
2012_05_tempmean.tif
2012_05_tempmean.color
2012_06_tempmean.tif
2012_06_tempmean.color
2012_07_tempmean.tif
2012_07_tempmean.color
2012_08_tempmean.tif
2012_08_tempmean.color
2012_09_tempmean.tif
2012_09_tempmean.color
2012_10_tempmean.tif
2012_10_tempmean.color
2012_11_tempmean.tif
2012_11_tempmean.color
2012_12_tempmean.tif
2012_12_tempmean.color
list.txt
proj.txt
init.txt
readme.txt
metadata.txt
cat init.txt
stds_type=strds
format=GTiff
temporal_type=absolute
semantic_type=mean
number_of_maps=48
north=320000.0
south=10000.0
east=935000.0
west=120000.0
cat proj.txt
+proj=lcc
+lat_1=36.16666666666666
+lat_2=34.33333333333334
+lat_0=33.75
+lon_0=-79
+x_0=609601.22
+y_0=0
+no_defs
+a=6378137
+rf=298.257222101
+towgs84=0.000,0.000,0.000
+to_meter=1
cat list.txt
2012_01_tempmean|2012-01-01 00:00:00|2012-02-01 00:00:00
2012_02_tempmean|2012-02-01 00:00:00|2012-03-01 00:00:00
2012_03_tempmean|2012-03-01 00:00:00|2012-04-01 00:00:00
2012_04_tempmean|2012-04-01 00:00:00|2012-05-01 00:00:00
2012_05_tempmean|2012-05-01 00:00:00|2012-06-01 00:00:00
2012_06_tempmean|2012-06-01 00:00:00|2012-07-01 00:00:00
2012_07_tempmean|2012-07-01 00:00:00|2012-08-01 00:00:00
2012_08_tempmean|2012-08-01 00:00:00|2012-09-01 00:00:00
2012_09_tempmean|2012-09-01 00:00:00|2012-10-01 00:00:00
2012_10_tempmean|2012-10-01 00:00:00|2012-11-01 00:00:00
2012_11_tempmean|2012-11-01 00:00:00|2012-12-01 00:00:00
2012_12_tempmean|2012-12-01 00:00:00|2013-01-01 00:00:00
cat readme.txt
This space time raster dataset was exported with t.rast.export of GRASS GIS 7
Files:
       *.tif  -- GeoTIFF raster files
     *.color  -- GRASS GIS raster color rules
     proj.txt -- Projection information in PROJ format
     init.txt -- GRASS GIS space time raster dataset information
     list.txt -- Time series file, lists all maps by name with interval
                 time stamps in ISO-Format. Field separator is |
 metadata.txt -- The output of t.info
   readme.txt -- This file
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.rast.import,</i> <i>t.create,</i> <i>t.info,</i> <i>r.out.gdal,</i> <i>r.pack,</i> <i>t.vect.export</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.rast.export source code (history)</p>
<p>Latest change: Thursday Dec 18 07:11:47 2025 in commit: cf870a5e49fd2643a55de543467edf5c2e61d640</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
