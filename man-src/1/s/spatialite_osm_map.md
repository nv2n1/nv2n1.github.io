---
title: "spatialite_osm_map(1)"
name: "spatialite_osm_map"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_osm_map/"
description: "spatialite_osm_map – load OSM-XML maps into a SpatiaLite DB"
---

<p>spatialite_osm_map – load OSM-XML maps into a SpatiaLite DB</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_osm_map
[-h] [-o pathname] [-d pathname] [-cs num] [-m] [-n] [-jo]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_osm_map</b> is a tool for loading OSM-XML maps into a SpatiaLite DB.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-o</b> <i>pathname</i>, <b>--osm-path</b> <i>pathname</i></dt> 
<dd>the OSM-XML file path <p>both OSM-XML (*.osm) and OSM-ProtoBuf (*.osm.pbf) are indifferently supported.</p> </dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB path</dd> 
<dt><b>-cs</b> <i>num</i>, <b>--cache-size</b> <i>num</i></dt> 
<dd>DB cache size (how many pages)</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd> 
<dt><b>-n</b>, <b>--no-spatial-index</b></dt> 
<dd>suppress R*Tree generation</dd> 
<dt><b>-jo</b>, <b>--journal-off</b></dt> 
<dd>unsafe (but faster) mode</dd>
</dl>
