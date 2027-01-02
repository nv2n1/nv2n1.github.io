---
title: "shpadd(1)"
name: "shpadd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shpadd/"
description: "shpadd – append a shape to an ESRI shapefile"
---

<p><b>shpadd</b> - append a shape to an ESRI shapefile</p>
<p>##SYNOPSIS <b>shpadd</b> <i>shp_file</i> [[<i>x</i> <i>y</i>] [+]]*</p>
<p>##DESCRIPTION Appends a shape to the shapefile determined from <i>shp_file</i>. The geometric data of the new shape consists of lists of <i>X/Y</i> points on the command line grouped into <i>parts</i>, with points in different parts separated by a plus (<b>+</b>) sign. If no points or parts are given then a shape of type NullShape is appended to the shapefile, and otherwise the type of the new shape is determined by the shapefile's header. See <b>shpdump</b>(1) for a description of shape types and how geometric data for parts are interpreted for a specific type. No geometric restrictions set by the shapefile specification are enforced by <b>shpadd</b>(1).</p>
<p>Shapefiles actually consist of two files with the same basename and extensions <b>.shp</b> and <b>.shx</b> (or <b>.SHP</b> and <b>.SHX</b>) containing the shape data and shape index respectively. The files to open are determined by first stripping any filename extension from file and attempting to open the files <i>shp_file</i><b>.shp</b> or <i>shp_file</i><b>.SHP</b>, and <i>shp_file</i><b>.shx</b> or <i>shp_file</i><b>.SHX</b> for the respective data and index files.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>shp_file</i></dt> 
<dd>the name of an existing shapefile.</dd> 
<dt><i>x1</i> <i>y1</i> <i>x2</i> <i>y2</i> ... <i>xn</i> <i>yn</i></dt> 
<dd>the set of x,y coordinates that describes the shape that you wish to add. Note that you must specify the correct number of parameters for a given type of shapefile. e.g.: for point shapefiles you have to pass 1 pair of XY coordinates and for a polygon shapefile you should pass at least 4 pairs of XY coordinates (where the first and the last point must have the same coordinates).</dd>
</dl>
<p>##EXAMPLE <b>shpadd</b> <i>testpolygon</i> 100000 7000000 250000 6500000 200000 6000000 100000 7000000</p>
<p>assuming that <i>testpolygon</i> is a polygon shapefile, this command line will insert a new shape (a triangle) into testpolygon with the following XY coordinates:</p>
<dl> 
 
<dd> <pre>vertice 0: 100000 7000000 (this will also be the vertice where the shape starts and ends)
vertice 1: 250000 6500000
vertice 2: 200000 6000000
vertice 3: 100000 7000000</pre> </dd> 
 

</dl>
<p>##EXIT STATUS</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Missing <i>shp_file</i> argument, the shapefile can't be opened, or the program ran out of memory.</dd>
</dl>
<p>##DIAGNOSTICS The following diagnostics may be issued on stdout:</p>
<p>Unable to open:<i>shp_file</i></p>
<p>Out of memory</p>
<p>##AUTHOR <b>shpadd</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw.</p>
<p>##BUGS Coordinate values that can't be be parsed by <b><a href="/docs/linux/man/3-sscanf/">sscanf</a></b>(3) get undefined values. There's no way to give measure or <i>Z</i> data to vertices in a shape, but those are always set to zero if the shapefile's shape type requires those values. <b>MultiPatch</b> shape types aren't supported.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
