---
title: "spatialite_osm_net(1)"
name: "spatialite_osm_net"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_osm_net/"
description: "spatialite_osm_net – load OSM-XML roads into a SpatiaLite DB"
---

<p>spatialite_osm_net – load OSM-XML roads into a SpatiaLite DB</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_osm_net
[-h] [-o pathname] [-d pathname] [-T table_name] [-cs num] [-m] [-n] [-jo] [-2] [--roads | --railways] [-ot path] [-tf path]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_osm_net</b> is a tool for loading OSM-XML roads into a SpatiaLite DB.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-o</b> <i>pathname</i>, <b>--osm-path</b> <i>pathname</i></dt> 
<dd>the OSM-XML file path <p>both OSM-XML (*.osm) and OSM-ProtoBuf (*.osm.pbf) are indifferently supported.</p> </dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB path</dd> 
<dt><b>-T</b> <i>table_name</i>, <b>--table</b> <i>table_name</i></dt> 
<dd>the db table to be fed</dd> 
<dt><b>-cs</b> <i>num</i>, <b>--cache-size</b> <i>num</i></dt> 
<dd>DB cache size (how many pages)</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd> 
<dt><b>-n</b>, <b>--no-spatial-index</b></dt> 
<dd>suppress R*Tree generation</dd> 
<dt><b>-jo</b>, <b>--journal-off</b></dt> 
<dd>unsafe (but faster) mode</dd> 
<dt><b>-2</b>, <b>--undirectional</b></dt> 
<dd>double arcs</dd> 
<dt><b>--roads</b></dt> 
<dd>extract roads (default)</dd> 
<dt><b>--railways</b></dt> 
<dd>extract railways</dd> 
<dt><b>-ot</b> <i>path</i>, <b>--out-template</b> <i>path</i></dt> 
<dd>creates a default template-file</dd> 
<dt><b>-tf</b> <i>path</i>, <b>--template-file</b> <i>path</i></dt> 
<dd>using a template-file</dd>
</dl>
