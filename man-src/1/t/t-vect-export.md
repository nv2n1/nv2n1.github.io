---
title: "t.vect.export(1)"
name: "t-vect-export"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t-vect-export/"
description: "t.vect.export – Exports a space time vector dataset as GRASS specific archive file."
---

<p><i></i><b>t.vect.export</b> - Exports a space time vector dataset as GRASS specific archive file.</p> <h2>KEYWORDS</h2>
<p>temporal, export, vector, time</p> <h2>SYNOPSIS</h2>
<p>t.vect.export t.vect.export --help t.vect.export input=name output=name [directory=name] [compression=string] [format=string] [where=sql_query] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of the input space time vector dataset</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of a space time vector dataset archive</dd> 
<dt><b>directory</b>=<i>name</i></dt> 
<dd>Path to the work directory, default is /tmp <br/> Default: <i>/tmp</i></dd> 
<dt><b>compression</b>=<i>string</i></dt> 
<dd>Compression method of the tar archive <br/> Options: <i>no, gzip, bzip2</i> <br/> Default: <i>bzip2</i></dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>The export format of a single vector map <br/> Supported are GML and GPKG via v.out.ogr and the GRASS package format of v.pack <br/> Options: <i>GML, GPKG, pack</i> <br/> Default: <i>GML</i></dd> 
<dt><b>where</b>=<i>sql_query</i></dt> 
<dd>WHERE conditions of SQL statement without ’where’ keyword used in the temporal GIS framework <br/> Example: start_time &gt; ’2001-01-01 12:30:00’</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>t.vect.export</i> exports a space time vector dataset (stvds) to a tar archive as either GML (using <i>v.out.ogr</i>) or GRASS pack files. In addition to the pack or GML files, several metadata files are also created in the archive that describe the temporal layout. All time stamps are stored in the file &quot;list.txt&quot;, for each map one row. The name of the map, the start time and the end time are written. In case of a time instance, the start time is equal to the end time. The &quot;init.txt&quot; file stores the temporal type, the number of maps, the chosen export format and some other metadata. The &quot;proj.txt&quot; file stores the coordinate reference system information as a proj4 string of the project the space time vector dataset was exported from. The file &quot;readme.txt&quot; describes the file format. The output of <i>v.info</i> for each vector map in the space time dataset is stored in &quot;metadata.txt&quot;.</p>
<p>The tar archive can be compressed using the <b>compress</b> option. Gzip and bzip2 (default) are available. A <b>where</b> option can be specified, to export only a subset of the space time dataset. Archives exported with <i>t.vect.export</i> can be imported with <i>t.vect.import</i>.</p> <h2>NOTES</h2>
<p>The name of output file has to carry the suffix of the archive type, the following suffix can be used:</p> <ul> <li><b>.tar</b> in the case of <b>compress=no</b></li> <li><b>.tar.bzip2</b> in the case of <b>compress=bzip2</b></li> <li><b>.tar.gzip</b> in the case of <b>compress=gzip</b></li>
</ul> <h2>EXAMPLE</h2>
<p>In this example, five vector maps are created and registered in a single space time vector dataset named <i>random_locations</i>. Each vector map represents random locations within the boundary of the state taken at 1 month intervals. <br/>
</p>
<pre>t.vect.export input=shoreline output=shoreline_nc.tar.bzip2
tar xvfj shoreline_nc.tar.bzip2
shoreline_1849_1873.xml
shoreline_1849_1873.xsd
shoreline_1925_1946.xml
shoreline_1925_1946.xsd
shoreline_1970_1988.xml
shoreline_1970_1988.xsd
shoreline_1997.xml
shoreline_1997.xsd
shoreline_1998.xml
shoreline_1998.xsd
shoreline_2003.xml
shoreline_2003.xsd
shoreline_2004.xml
shoreline_2004.xsd
shoreline_2009.xml
shoreline_2009.xsd
list.txt
proj.txt
init.txt
readme.txt
metadata.txt
cat init.txt
stds_type=stvds
format=GML
temporal_type=relative
semantic_type=mean
relative_time_unit=years
number_of_maps=8
north=1039175.31479
south=9403.301982
east=3052352.00337
west=651481.84739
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
shoreline_1849_1873|1849|1873
shoreline_1925_1946|1925|1946
shoreline_1970_1988|1970|1988
shoreline_1997|1997|1997
shoreline_1998|1998|1998
shoreline_2003|2003|2003
shoreline_2004|2004|2004
shoreline_2009|2009|2009
cat readme.txt
This space time vector dataset was exported with t.vect.export of GRASS GIS 7
Files:
       *.xml  -- Vector GML files
     proj.txt -- Projection information in PROJ format
     init.txt -- GRASS GIS space time vector dataset information
     list.txt -- Time series file, lists all maps by name with interval
                 time stamps in ISO-Format. Field separator is |
 metadata.txt -- The output of t.info
   readme.txt -- This file
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>t.vect.import,</i> <i>t.create,</i> <i>t.info,</i> <i>v.out.ogr,</i> <i>v.unpack,</i> <i>t.rast.export</i> <i></i></p> <h2>AUTHOR</h2>
<p>Sören Gebbert, Thünen Institute of Climate-Smart Agriculture</p> <h2>SOURCE CODE</h2>
<p>Available at: t.vect.export source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Temporal index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
