---
title: "shpcreate(1)"
name: "shpcreate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shpcreate/"
description: "shpcreate – create an empty ESRI shapefile"
---

<p><b>shpcreate</b> - create an empty ESRI shapefile</p>
<p>##SYNOPSIS <b>shpcreate</b> <i>shp_file</i> [<b>point</b>|<b>arc</b>|<b>polygon</b>|<b>multipoint</b>]</p>
<p>##DESCRIPTION Creates an empty shapefile supporting shapes of the given type. Shapefiles actually consist of two files with the same basename and extensions <b>.shp</b> and <b>.shx</b> (or <b>.SHP</b> and <b>.SHX</b>) containing the shape data and shape index respectively. The files to create are determined by first stripping any filename extension from <i>shp_file</i> and attempting to create the files <i>shp_file</i><b>.shp</b> or <i>shp_file</i><b>.SHP</b>, and <i>shp_file</i><b>.shx</b> or <i>shp_file</i><b>.SHX</b> for the respective data and index files. The supported values for the <i>shapetype</i> argument are: <b>point</b>, <b>arc</b>, <b>polygon</b>, and <b>multipoint</b>.</p>
<p>##OPTIONS</p>
<dl> 
<dt><i>shp_file</i></dt> 
<dd>the name of the shapefile to be created. Doesn't need the extension</dd> 
<dt><b>point</b>|<b>arc</b>|<b>polygon</b>|<b>multipoint</b></dt> 
<dd>the type of shapefile that you wish to create. Must specify a valid option.</dd>
</dl>
<p>##EXAMPLE <b>shpcreate</b> <i>testpolygon</i> <b>polygon</b></p>
<p>this will create a polygon shapefile named testpolygon (in fact <i>testpolygon</i><b>.shp</b> and <i>testpolygon</i><b>.shx</b> will be created).</p>
<p>##EXIT STATUS</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful program execution.</dd> 
<dt><b>1</b></dt> 
<dd>Missing <i>shp_file</i> or <i>shapetype</i> argument.</dd> 
<dt><b>2</b></dt> 
<dd>Unknown shapetype.</dd> 
<dt><b>3</b></dt> 
<dd>Unable to create the shapefile.</dd>
</dl>
<p>##DIAGNOSTICS The following diagnostics may be issued on stdout:</p>
<p>Shape Type `<i>shapetype</i>' not recognised.</p>
<p>Unable to create:<i>shp_file</i></p>
<p>##AUTHOR <b>dbfdump</b> is part of shapelib, maintained by Frank Warmerdam. This guide was created by Eduardo Patoo Kanegae and converted to manpage by Johan Van de Wauw. It was further enhanced with the man page written by Joonas Pihlaja (jpihlaja@cc.helsinki.fi).</p>
<p>##SEE ALSO <b>dbfadd</b>(1), <b>dbfcat</b>(1), <b>dbfcreate</b>(1), <b>dbfdump</b>(1), <b>dbfinfo</b>(1), <b>shpadd</b>(1), <b>shpcat</b>(1), <b>shpcentrd</b>(1), <b>shpdump</b>(1), <b>shpdxf</b>(1), <b>shpfix</b>(1), <b>shpinfo</b>(1), <b>shpproj</b>(1), <b>shprewind</b>(1), <b>shptest</b>(1)</p>
