---
title: "spatialite_tool(1)"
name: "spatialite_tool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_tool/"
description: "spatialite_tool – CLI tool for Shapefile import/export"
---

<p>spatialite_tool – CLI tool for Shapefile import/export</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_tool
[-h | -i | -e] [-dbf pathname] [-shp pathname] [-d pathname] [-t table_name] [-g col_name] [-c charset_name] [-s SRID] [--type [POINT | LINESTRING | POLYGON | MULTIPOINT] ] [-2] [-k]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_tool</b> is an utility CLI tool for Shapefile import / export.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-i</b>, <b>--import</b></dt> 
<dd>import (CSV/TXT, DBF or SHP)</dd> 
<dt><b>-e</b>, <b>--export-shp</b></dt> 
<dd>exporting some shapefile</dd> 
<dt><b>-dbf</b> <i>pathname</i>, <b>--dbf-path</b> <i>pathname</i></dt> 
<dd>the full DBF path</dd> 
<dt><b>-shp</b> <i>pathname</i>, <b>--shapefile</b> <i>pathname</i></dt> 
<dd>the shapefile path (NO SUFFIX)</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB path</dd> 
<dt><b>-t</b> <i>table_name</i>, <b>--table</b> <i>table_name</i></dt> 
<dd>the db geotable</dd> 
<dt><b>-g</b> <i>col_name</i>, <b>--geometry-column</b> <i>col_name</i></dt> 
<dd>the Geometry column</dd> 
<dt><b>-c</b> <i>charset_name</i>, <b>--charset</b> <i>charset_name</i></dt> 
<dd>a charset name</dd> 
<dt><b>-s</b> <i>SRID</i>, <b>--srid</b> <i>SRID</i></dt> 
<dd>the SRID</dd> 
<dt><b>--type</b> [POINT | LINESTRING | POLYGON | MULTIPOINT]</dt> 
<dd>the geometry type</dd> 
<dt><b>-2</b>, <b>--coerce-2d</b></dt> 
<dd>coerce to 2D geoms (x,y)</dd> 
<dt><b>-k</b>, <b>--compressed</b></dt> 
<dd>apply geometry compression</dd>
</dl> <h2>EXAMPLE</h2>
<pre>spatialite_tool -i -dbf abc.dbf -d db.sqlite -t tbl -c CP1252
      </pre>

<pre>spatialite_tool -i -shp abc -d db.sqlite -t tbl -c CP1252 [-s 4326] [-g geom]
      </pre>

<pre>spatialite_tool -i -shp abc -d db.sqlite -t tbl -c CP1252 [-s 4326] [-2] [-k]
      </pre>

<pre>spatialite_tool -e -shp abc -d db.sqlite -t tbl -g geom -c CP1252 [--type POINT]
      </pre>
