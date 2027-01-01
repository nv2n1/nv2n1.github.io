---
title: "v.out.ogr(1)"
name: "v-out-ogr"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-out-ogr/"
description: "v.out.ogr – Exports a vector map layer to any of the supported OGR vector formats. By default a vector map layer is exported to OGC GeoPackage format."
---

<p><i></i><b>v.out.ogr</b> - Exports a vector map layer to any of the supported OGR vector formats. <br/> By default a vector map layer is exported to OGC GeoPackage format.</p> <h2>KEYWORDS</h2>
<p>vector, export, output, OGR</p> <h2>SYNOPSIS</h2>
<p>v.out.ogr v.out.ogr --help v.out.ogr [-uasce2mnl] input=name [layer=string] [type=string[,string,...]] output=name format=string [output_layer=string] [output_type=string[,string,...]] [dsco=string[,string,...]] [lco=string[,string,...]] [method=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-u</b></dt> 
<dd>Open an existing OGR datasource for update</dd> 
<dt><b>-a</b></dt> 
<dd>Append to existing layer <br/> A new OGR layer is created if it does not exist</dd> 
<dt><b>-s</b></dt> 
<dd>Skip export of GRASS category ID (’cat’) attribute</dd> 
<dt><b>-c</b></dt> 
<dd>Also export features without category (not labeled). Otherwise only features with category are exported.</dd> 
<dt><b>-e</b></dt> 
<dd>Use ESRI-style .prj file format (applies to Shapefile output only)</dd> 
<dt><b>-2</b></dt> 
<dd>Force 2D output even if input is 3D (applies to Shapefile output only) <br/> Useful if input is 3D but all z coordinates are identical</dd> 
<dt><b>-m</b></dt> 
<dd>Export vector data as multi-features</dd> 
<dt><b>-n</b></dt> 
<dd>Create a new empty layer in defined OGR datasource and exit. Nothing is read from input.</dd> 
<dt><b>-l</b></dt> 
<dd>List supported output formats and exit</dd> 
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
<dd>Name of input vector map to export <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Feature type(s) <br/> Combination of types is not supported by all output formats. Default is to use first type found in input vector map. <br/> Options: <i>point, line, boundary, centroid, area, face, kernel, auto</i> <br/> Default: <i>auto</i></dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of output OGR datasource <br/> For example: ESRI Shapefile: filename or directory for storage <br/>             PostGIS database: connection string</dd> 
<dt><b>format</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Data format to write <br/> Options: <i>AmigoCloud, BAG, CSV, Carto, DGN, DXF, ESRI_Shapefile, Elasticsearch, FITS, FlatGeobuf, GML, GMLAS, GPKG, GPSBabel, GPX, GeoJSON, GeoJSONSeq, GeoRSS, JML, JP2OpenJPEG, JSONFG, KML, MBTiles, MEM, MSSQLSpatial, MVT, MapInfo_File, MapML, MiraMonVector, MySQL, NGW, ODS, OGR_GMT, OpenFileGDB, PCIDSK, PDF, PDS4, PGDUMP, PMTiles, PostgreSQL, S57, SQLite, Selafin, VDV, VICAR, WAsP, XLSX, netCDF</i> <br/> Default: <i>GPKG</i></dd> 
<dt><b>output_layer</b>=<i>string</i></dt> 
<dd>Name for output OGR layer. If not specified, input name is used <br/> For example: ESRI Shapefile: shapefile name <br/>             PostGIS database: table name</dd> 
<dt><b>output_type</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Optionally change default output type <br/> Options: <i>line, boundary</i> <br/> Default: <i></i> <br/> <b>line</b>: export area boundaries as linestrings <br/> <b>boundary</b>: export lines as polygons</dd> 
<dt><b>dsco</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>OGR dataset creation option (format specific, NAME=VALUE) <br/> Default: <i></i></dd> 
<dt><b>lco</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>OGR layer creation option (format specific, NAME=VALUE) <br/> Default: <i></i></dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Method to use for export, default is fast export, use slow export in case of problems with the fast method <br/> Options: <i>fast, slow</i> <br/> Default: <i>fast</i> <br/> <b>fast</b>: new, faster method <br/> <b>slow</b>: old, slower method</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.out.ogr</i> converts GRASS vector map layer to any of the supported OGR vector formats (including OGC GeoPackage, ESRI Shapefile, SpatiaLite or GML).</p>
<p>OGR (Simple Features Library) is part of the GDAL library, so you need to install this library to use <i>v.out.ogr</i>.</p>
<p>The OGR library supports many various formats including:</p> <ul> <li>OGC GeoPackage</li> <li>ESRI Shapefile</li> <li>PostGIS</li> <li>SpatiaLite</li> <li>CSV</li> <li>GML</li> <li>KML</li> <li>Mapinfo File</li> <li>TIGER</li> <li>... and many others</li>
</ul><p>The list of supported formats is printed with the <i>-l</i> flag.</p><p>For further available other supported formats go here.</p> <h2>NOTES</h2>
<p>By default, islands will appear as holes inside surrounding areas. To export polygons with holes into, e.g., a Esri Shapefile, and make the holes appear as filled areas, the flag <b>-c</b> has to be used.</p>
<p><i>v.out.ogr</i> exports 3D vector data as 2.5D simple features if possible (not supported by all formats). For exporting 3D vector data as 2D simple features, use <b>-2</b> flag.</p>
<p>By default, <i>v.out.ogr</i> converts GRASS vector data to single simple features. If GRASS feature has more categories defined in the given <b>layer</b>, then this feature is exported multiple times. GRASS features without category are skipped by default. To export features also without category, the <b>-c</b> flag must be given.</p>
<p>When <b>-m</b> flag is given, <i>v.out.ogr</i> export GRASS vector data as multi-features. Multi-feature is formed by GRASS features with the same category. When <b>-c</b> flag is given, the module also export GRASS features without category as one multi-feature. Note that multi-features are not supported by all formats.</p>
<p>ESRI Shapefile export: note that due to the DBF table specifications column names may not be longer than 10 characters.</p>
<p>Performance: export to SQLite based formats including OGC GeoPackage may become faster with the environmental variable OGR_SQLITE_CACHE=1024 being set (value depends on available RAM, see OGR ConfigOptions).</p> <h2>EXAMPLES</h2> <h3>Export to OGC GeoPackage</h3>
<p>Export lines from a GRASS vector map to OGC GeoPackage format: <br/>
</p>
<pre>v.out.ogr input=roadsmajor type=line output=roadsmajor.gpkg
</pre>
<p>Export areas from GRASS vector map to OGC GeoPackage format, converting islands (holes) to filled polygons: <br/>
</p>
<pre>v.out.ogr -c input=areas_islands type=area output=areas_islands.gpkg
</pre>
<p>Export mixed geometry type GRASS vector map to OGC GeoPackage format: <br/>
</p>
<pre>v.out.ogr input=generic_vector output=mixed_geometry.gpkg
</pre> <h3>Export to ESRI Shapefile</h3>
<p>Export lines from GRASS vector map to Shapefile format: <br/>
</p>
<pre>v.out.ogr input=roadsmajor type=line format=ESRI_Shapefile output=lines.shp
</pre>
<p>Export areas from GRASS vector map to Shapefile format, converting islands (holes) to filled polygons: <br/>
</p>
<pre>v.out.ogr -c input=areas_islands type=area format=ESRI_Shapefile output=areas_islands.shp
</pre>
<p>Export 3D lines from GRASS vector map to Shapefile format: <br/>
</p>
<pre>v.out.ogr input=lines_3d type=line format=ESRI_Shapefile output=lines_3d.shp lco=&quot;SHPT=ARCZ&quot;
</pre>
<p>Export 3D points (e.g., Lidar points) from GRASS vector map to Shapefile format <br/>
</p>
<pre>v.out.ogr points_3d type=point format=ESRI_Shapefile output=points_3d.shp lco=&quot;SHPT=POINTZ&quot;
</pre>
<p>Export 3D faces from GRASS vector map to Shapefile format: <br/>
</p>
<pre>v.out.ogr input=objects_3d type=face format=ESRI_Shapefile output=faces_3d.shp lco=&quot;SHPT=POLYGONZ&quot;
</pre>
<p>Export 3D faces from GRASS vector map to Shapefile format, automatic 3D setting: <br/>
</p>
<pre>v.out.ogr input=objects_3d type=face format=ESRI_Shapefile output=faces_3d.shp&quot;
</pre> <h3>Export to GML</h3>
<p>Export lines from GRASS vector map to GML format (generates ’/tmp/testogr.gml’ file with layer ’testogr’): <br/>
</p>
<pre>v.out.ogr input=multi type=line output=/tmp/testogr.gml output_layer=testogr format=GML
</pre> <h3>Export to PostgreSQL/PostGIS</h3>
<p>Export areas from GRASS vector map to PostGIS database: <br/>
</p>
<pre>v.out.ogr input=polygons type=area output=&quot;PG:host=localhost dbname=postgis user=postgres&quot; output_layer=polymap format=PostgreSQL
</pre>
<p><i>Note:</i> For exporting GRASS vector data to PostGIS database can be also used <i>v.out.postgis</i> module. This module is not based on OGR library and supports beside simple features also topological format (PostGIS Topology).</p> <h3>Export to KML (Google Earth)</h3>
<p>Export faces (3D vectors) from GRASS vector map to KML format for Google Earth: <br/>
</p>
<pre>v.out.ogr input=buildings_3d output=buildings_3d.kml output_layer=buildings_3d format=KML type=face
</pre>
<p>Generate and export GRASS vector &quot;asteroid&quot; map (faces, 3D vectors) to KML format for Google Earth: <br/>
</p>
<pre># near Raleigh (NC, USA)
g.region n=35.73952587 s=35.73279182 w=-78.68263928 e=-78.67499517
# two layers of random points
v.random -z output=random3d_a n=10 zmin=0 zmax=200
v.random -z output=random3d_b n=15 zmin=400 zmax=600
# merge into one 3D points map
v.patch input=random3d_a,random3d_b output=random3d
# generate 3D convex hull
v.hull input=random3d output=&quot;random3d_hull&quot;
# export to KML 3D
v.out.ogr input=random3d_hull output=random3d_hull.kml format=KML type=face dsco=&quot;AltitudeMode=absolute&quot;
# now open KML file ’random3d_hull.kml’ in Google Earth or NASA WorldWind or ...
</pre> <h2>REFERENCES</h2> <ul> <li>OGR vector library</li> <li>OGR vector library C API documentation</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>v.out.postgis,</i> <i>db.out.ogr,</i> <i>v.external,</i> <i>v.external.out,</i> <i>v.in.ogr,</i> <i>v.pack</i> <i></i></p> <h2>AUTHORS</h2>
<p>Radim Blazek, ITC-Irst, Trento, Italy <br/> Some contributions: Markus Neteler <br/> Multi-feature support by Martin Landa, Czech Technical University in Prague, 2013</p> <h2>SOURCE CODE</h2>
<p>Available at: v.out.ogr source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
