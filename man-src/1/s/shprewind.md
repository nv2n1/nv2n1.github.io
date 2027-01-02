---
title: "shprewind(1)"
name: "shprewind"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shprewind/"
description: "shprewind – validates and resets the winding order of rings"
---

<p><b>shprewind</b> - validates and resets the winding order of rings</p>
<p>##SYNOPSIS <b>shprewind</b> <i>in_shp_file</i> <i>out_shp_file</i></p>
<p>##DESCRIPTION Validates and resets the winding order of rings in polygon geometries to match the ordering required by shapefile specification. This is useful for shapefiles having troubles when checked with a 'shpdump -validate'.</p>
<p>Makes a copy of the shapefile <i>in_shp_file</i> to <i>out_shp_file</i> and fixes the orientation of points in the rings of <b>Polygon</b>, <b>PolygonZ</b>, and <b>PolygonM</b> typed shapes to conform to the shapefile specification. According to the specification, the vertices of outer rings should be oriented clockwise on the <i>X/Y</i> plane, and those of inner rings counterclockwise.</p>
<p>Shapefiles actually consist of two files with the same basename and extensions <b>.shp</b> and <b>.shx</b> (or <b>.SHP</b> and <b>.SHX</b>) containing the shape data and shape index respectively. The files to open are determined by first stripping any filename extension from <i>in_shp_file</i> and attempting to open the files <i>in_shp_file</i><b>.shp</b> or <i>in_shp_file</i><b>.SHP</b>, and <i>in_shp_file</i><b>.shx</b> or <i>in_shp_file</i><b>.SHX</b> for the respective data and index files. The files to create from <i>out_shp_file</i> are determined by stripping any filename extension from <i>out_shp_file</i> and appending <b>.shp</b> and <b>.shx</b> suffixes for the respective data and index files.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>in_shp_file</i></dt> 
<dd>the name of an existing shapefile.</dd> 
<dt><i>out_shp_file</i></dt> 
<dd>the name of the new fixed shapefile that will be created.</dd>
</dl>
<p>##EXIT STATUS</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Missing <i>in_shp_file</i> or <i>out_shp_file</i> arguments, failed to open shapefile <i>in_shp_file</i> or create shapefile <i>out_shp_file</i>.</dd>
</dl>
<p>##DIAGNOSTICS The following diagnostics may be issued on stdout:</p>
<p>Unable to open:<i>in_shp_file</i></p>
<p>Unable to create:<i>out_shp_file</i></p>
<p><i>count</i> objects rewound.</p>
<p>##EXAMPLE <b>shprewind</b> <i>badshapefile</i> <i>newshapefile</i></p>
<p>##AUTHOR <b>shprewind</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw. It was further enhanced with the man page written by Joonas Pihlaja (jpihlaja@cc.helsinki.fi).</p>
<p>##BUGS The implementation assumes that there is at most one outer ring in each shape, that it is the first ring in a shape, and all other rings in a shape are inner rings. Polygons inside <b>MultiPatch</b> shape types aren't rewound.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shptest</b>(1)</p>
