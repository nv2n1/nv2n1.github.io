---
title: "spatialite_gml(1)"
name: "spatialite_gml"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_gml/"
description: "spatialite_gml – load GML into a SpatiaLite DB"
---

<p>spatialite_gml – load GML into a SpatiaLite DB</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_gml
[-h] [-g pathname] [-d pathname] [-t name] [-m] [-n]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_gml</b> is a tool for loading GML into a SpatiaLite DB.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-g</b> <i>pathname</i>, <b>--gml-path</b> <i>pathname</i></dt> 
<dd>the GML-XML file path</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB path</dd> 
<dt><b>-t</b> <i>name</i>, <b>--table-name</b> <i>name</i></dt> 
<dd>the DB table name</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd> 
<dt><b>-n</b>, <b>--no-spatial-index</b></dt> 
<dd>suppress R*Tree generation</dd>
</dl>
