---
title: "v.import(1)"
name: "v-import"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-import/"
description: "v.import – Imports vector data into a GRASS vector map using OGR library and reprojects on the fly."
---

<p><i></i><b>v.import</b> - Imports vector data into a GRASS vector map using OGR library and reprojects on the fly.</p> <h2>KEYWORDS</h2>
<p>vector, import, projection</p> <h2>SYNOPSIS</h2>
<p>v.import v.import --help v.import [-flo] input=string [layer=string[,string,...]] [output=name] [extent=string] [encoding=string] [snap=float] [epsg=integer] [datum_trans=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>List supported OGR formats and exit</dd> 
<dt><b>-l</b></dt> 
<dd>List available OGR layers in data source and exit</dd> 
<dt><b>-o</b></dt> 
<dd>Override projection check (use current project’s CRS) <br/> Assume that the dataset has the same coordinate reference system (CRS) as the current project</dd> 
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
<dt><b>input</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of OGR datasource to be imported</dd> 
<dt><b>layer</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>OGR layer name. If not given, all available layers are imported</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map (default: input)</dd> 
<dt><b>extent</b>=<i>string</i></dt> 
<dd>Output vector map extent <br/> Options: <i>input, region</i> <br/> Default: <i>input</i> <br/> <b>input</b>: extent of input map <br/> <b>region</b>: extent of current region</dd> 
<dt><b>encoding</b>=<i>string</i></dt> 
<dd>Encoding value for attribute data</dd> 
<dt><b>snap</b>=<i>float</i></dt> 
<dd>Snapping threshold for boundaries (map units) <br/> A suitable threshold is estimated during import <br/> Default: <i>-1</i></dd> 
<dt><b>epsg</b>=<i>integer</i></dt> 
<dd>EPSG projection code <br/> Options: <i>1-1000000</i></dd> 
<dt><b>datum_trans</b>=<i>integer</i></dt> 
<dd>Index number of datum transform parameters <br/> -1 to list available datum transform parameters <br/> Options: <i>-1-100</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.import</i> imports vector data from files and database connections supported by the OGR library into the current project (previously called location) and mapset. If the coordinate reference system (CRS) of the input does not match the CRS of the project, the input is reprojected into the current project. In case that the CRS of the input map does match the CRS of the project, the input is imported directly.</p> <h3>Supported Vector Formats</h3>
<p><i>v.import</i> uses the OGR library which supports various vector data formats including ESRI Shapefile, Mapinfo File, UK .NTF, SDTS, TIGER, IHO S-57 (ENC), DGN, GML, GPX, AVCBin, REC, Memory, OGDI, and PostgreSQL, depending on the local OGR installation. For details see the OGR web site. The OGR (Simple Features Library) is part of the GDAL library, hence GDAL needs to be installed to use <i>v.import</i>.</p>
<p>The list of actually supported formats can be printed by <b>-f</b> flag.</p> <h2>NOTES</h2>
<p><i>v.import</i> checks the CRS metadata of the dataset to be imported against that of the current project. If not identical a related error message is shown. <br/> To override this CRS check (i.e. to use current project’s CRS) by assuming that the dataset has the same CRS as the current project the <b>-o</b> flag can be used. This is also useful when geodata to be imported do not contain any CRS metadata at all. The user must be sure that the CRS is identical in order to avoid introducing data errors.</p> <h3>Topology cleaning</h3>
<p>When importing polygons, non-topological polygons are converted to topological areas. If the input polygons contain errors (unexpected overlapping areas, small gaps between polygons, or warnings about being unable to calculate centroids), the import might need to be repeated using a <i>snap</i> value as suggested in the output messages. The default value of snap=-1 means that no snapping will be done.</p>
<p>The <i>snap</i> threshold defines the maximal distance from one to another vertex in map units (for latitude-longitude projects in degrees). If there is no other vertex within <i>snap</i> distance, no snapping will be done. Note that a too large value can severely damage area topology, beyond repair.</p>
<p><i>Post-processing:</i> Snapped boundaries may need to be cleaned with <i>v.clean</i>, using its tools <i>break,rmdupl,rmsa</i>. For details, refer to the <i>v.clean</i> manual page.</p> <h2>EXAMPLE</h2>
<pre># import SHAPE file at full extent and reproject to current project CRS
v.import input=research_area.shp output=research_area extent=input
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>v.clean,</i> <i>v.in.lines,</i> <i>v.in.ogr,</i> <i>v.proj</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Metz <br/> Improvements: Martin Landa, Anna Petrasova</p> <h2>SOURCE CODE</h2>
<p>Available at: v.import source code (history)</p>
<p>Latest change: Sunday Nov 09 19:22:25 2025 in commit: 7335bd572fec91187fef5f9a6c2e984caf4650fc</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
