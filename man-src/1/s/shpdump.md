---
title: "shpdump(1)"
name: "shpdump"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shpdump/"
description: "shpdump – dumps as text and/or validates the content of an ESRI shapefile"
---

<p><b>shpdump</b> - dumps as text and/or validates the content of an ESRI shapefile</p>
<p>##SYNOPSIS <b>shpdump</b> [-<i>validate</i>] <i>shp_file</i></p>
<p>##DESCRIPTION Prints the contents of the shapefile <i>shp_file</i> to standard output in textual format. Shapefiles actually consist of two files with the same basename and extensions <b>.shp</b> and <b>.shx</b> (or <b>.SHP</b> and <b>.SHX</b>) containing the shape data and shape index respectively. The files to open are determined by first stripping any filename extension from <i>shp_file</i> and attempting to open the files <i>shp_file</i><b>.shp</b> or <i>shp_file</i><b>.SHP</b>, and <i>shp_file</i><b>.shx</b> or <i>shp_file</i><b>.SHX</b> for the respective data and index files.</p>
<p>Output consists of a header giving number and type of shapes in the file and the bounds for the minimum and maximum <i>X</i>, <i>Y</i>, <i>Z</i>, and <i>M</i> values appearing in the shapes. The header is followed by the geometric data for each shape in the file. All shapes in the file should be of the same type, except that <b>NullShape</b> typed shapes may be intermixed with any other type. The header has the form</p>
<dl> 
 
<dd> <pre>Shapefile Type: type # of Shapes: count
File Bounds: (minX,minY,minZ,minM)
         to  (maxX,maxY,maxZ,maxM)</pre> </dd> 
 

</dl>
<p>See section <b>SHAPE TYPES</b> below for the list of possible shape types.</p>
<p>Next for each shape in the file a header giving it's <i>shape_index</i>, it's type <i>type</i>, number of vertices <i>nVertices</i>, number of parts <i>nParts</i>, and bounding box is given, followed by the vertex data of each part.</p>
<dl> 
 
<dd> <pre>Shape:  shape_index (type) nVertices=nVertices, nParts=nParts
  Bounds: (minX,minY,minZ,minM)
      to  (maxX,maxY,maxZ,maxM)
  vertices of the first part
+ vertices of the second part...
+ vertices of the last part</pre> </dd> 
 

</dl>
<p>The <i>shape_index</i> of a shape is the number of the shape starting from zero in the shape file. Each vertex has the form</p>
<dl> 
 
<dd> <pre>(X,Y,Z,M)</pre> </dd> 
 

</dl>
<p>If there are multiple parts then the type of the part is appended appended to first vertex of each part, and the first vertex of the second and following parts is preceded by a plus (<b>+</b>) sign. The part type is <b>Ring</b> for all shape types except <b>MultiPatch</b> where it is the type of a surface patch. See below for the description of possible part types.</p>
<p>##SHAPE TYPES Each type of shape except <b>MultiPatch</b> typed shapes comes in three flavours: The normal unsuffixed type, where points lie in <i>X/Y</i>-space; a type with suffix <i>M</i> where points lie in <i>X/Y</i>-space and additionally have a <i>measure</i> value in <i>M</i>-space; and finally a type with suffix <i>Z</i> where points lie in <i>X/Y/Z</i>-space and also have a measure value in <i>M</i>-space.</p>
<dl> 
<dt><b>NullShape</b></dt> 
<dd>A shape without data. Shapes of this type may be intermixed with other shapes and are sometimes used to represented deleted or missing geometric data for a shape.</dd> 
<dt><b>Point</b> or <b>PointZ</b> or <b>PointM</b></dt> 
<dd>A single point.</dd> 
<dt><b>Arc</b> or <b>ArcZ</b> or <b>ArcM</b></dt> 
<dd>Piecewise linear paths. Shapes of this type may consist of multiple parts which may or may not intersect and/or connect. Arcs are called <b>PolyLines</b> in the shapefile specification.</dd> 
<dt><b>Polygon</b> or <b>PolygonZ</b> or <b>PolygonM</b></dt> 
<dd>Polygon shapes consist of one or more parts, called <i>rings</i>, that each define a closed path. Rings must contain at least four vertices with the first and last vertices being equal, and must not self-intersect. For shapes of type <b>Polygon</b>, the rings define a polygon with optional holes by giving the vertices of inner rings a counterclockwise orientation and the vertices of outer rings a clockwise orientation. Intersection and orientation is always computed in <i>X/Y</i>-space and never in <i>X/Y/M</i>-space.</dd> 
<dt><b>MultiPoint</b> or <b>MultiPointZ</b> or <b>MultiPointM</b></dt> 
<dd>A set of points.</dd> 
<dt><b>MultiPatch</b></dt> 
<dd>A <b>MultiPatch</b> represents one or more surfaces in <b>X/Y/Z</b>-space, and consists of a number of parts called it's <i>surface</i> <i>patches</i>. Each surface patch describes a either a surface or a hole in another surface, depending on the type of the patch. Patches may share a common boundary but may not otherwise intersect. The type of a patch may be one of</dd>
<dd><b>TriangleStrip</b>: A set of connected triangles. The first three points define the first triangle and every following point defines a new triangle using the new point and the two previous points.</dd> 
 
<dd><b>TriangleFan</b>: A set of connected triangles. The first three points define the first triangle and every following point defines a new triangle using the previous point, the current point, and the first point, thus forming a fan of triangles around the first point.</dd> 
 
<dd><b>OuterRing</b>: The outer ring of a sequence of rings defining a polygon with holes. All following parts of type <b>InnerRing</b> are taken to be the holes of the polygon. The sequence of rings ends with the first non-<b>InnerRing</b> typed part or the part of the shape, whichever comes first.</dd> 
 
<dd><b>InnerRing</b>: An inner ring in a sequence of rings defining a polygon with holes. This type of part may only follow an <b>OuterRing</b> or other <b>InnerRing</b> typed parts.</dd> 
 
<dd><b>FirstRing</b>: The first in a sequence of rings defining a polygon of unspecified type. The following parts of type <b>Ring</b> defines the other rings in the polygon. This type of part is used when the innerness or outerness of a polygon isn't known or applicable. The sequence of rings defining the polygon ends with the first non-<b>Ring</b> typed part or the last part of the shape, whichever comes first.</dd> 
 
<dd><b>Ring</b>: A ring in a sequence of rings defining a polygon of unspecified type. It may only follow a <b>FirstRing</b> or other <b>Ring</b> typed parts.</dd> 
 
<dd><b>UknownPartType</b>: This type is returned for parts whose type isn't recognised.</dd></dl>
<dl> 
<dt><b>UnknownShapeType</b></dt> 
<dd>This type is returned for shapes whose type isn't recognised.</dd>
</dl>
<p>##OPTIONS</p>
<dl> 
<dt>-<i>validate</i></dt> 
<dd>count the number of objects that have invalid ring ordenings</dd>
<dd>Performs validation on the orientation of inner and outer rings in <b>Polygon</b>, <b>PolygonZ</b>, and <b>PolygonM</b> objects. According to the shapefile specification outer rings should be given a clockwise orientation, and inner rings that define holes a counterclockwise orientation. If some rings of a shape are oriented the wrong way around then the following message is output after dumping that shape:</dd> 
 
<dd><i>count</i> rings wound in the wrong direction.</dd> 
 
<dd>In addition the total number of shapes with problem rings is output after the last shape has been dumped:</dd> 
 
<dd><i>count</i> object has invalid ring orderings.</dd></dl>
<dl> 
<dt><i>shp_file</i></dt> 
<dd>the name of an existing shapefile.</dd>
</dl>
<p>##EXIT STATUS</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>No shapefile <i>shp_file</i> was given or it couldn't be opened.</dd>
</dl>
<p>##EXAMPLE $ shpdump shapefile.shp</p>
<dl> 
 
<dd> <pre>Shapefile Type: Arc   # of Shapes: 3
File Bounds: ( 3531586.750, 7253086.100,0,0)
         to  ( 3536417.463, 7778375.875,0,0)
Shape:0 (Arc)  nVertices=2, nParts=1
  Bounds:( 3536397.797, 7253086.100, 0, 0)
      to ( 3536417.463, 7253163.597, 0, 0)
     ( 3536397.797, 7253163.597, 0, 0) Ring
     ( 3536417.463, 7253086.100, 0, 0)
Shape:1 (Arc)  nVertices=3, nParts=1
  Bounds:( 3458966.390, 7373335.808, 0, 0)
      to ( 3459141.856, 7373474.681, 0, 0)
     ( 3458966.390, 7373474.681, 0, 0) Ring
     ( 3458979.042, 7373466.273, 0, 0)
     ( 3459141.856, 7373335.808, 0, 0)
Shape:2 (Arc)  nVertices=7, nParts=1
  Bounds:( 3531586.750, 7777880.500, 0, 0)
      to ( 3532930.206, 7778375.875, 0, 0)
     ( 3531586.750, 7777880.500, 0, 0) Ring
     ( 3532228.265, 7778072.455, 0, 0)
     ( 3532310.897, 7778119.445, 0, 0)
     ( 3532367.866, 7778144.877, 0, 0)
     ( 3532440.559, 7778168.920, 0, 0)
     ( 3532506.504, 7778190.785, 0, 0)
     ( 3532930.206, 7778375.875, 0, 0)
$</pre> </dd> 
 

</dl>
<p>##DIAGNOSTICS The following diagnostics may be issued on stdout:</p>
<p>Unable to open:<i>shp_file</i></p>
<p>##AUTHOR <b>shpdump</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw. It was further enhanced with the man page written by Joonas Pihlaja (jpihlaja@cc.helsinki.fi).</p>
<p>##BUGS The <b>-</b><i>validate</i> option supports only one outer ring in a polygonal shape and assumes that the first ring in a shape is the outer ring. It doesn't support polygons inside <b>MultiPatch</b> shapes. The <i>X</i> and <i>Y</i> coordinates of a point are printed to three decimal places only.</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpcreate</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
