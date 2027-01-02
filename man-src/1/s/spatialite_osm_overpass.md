---
title: "spatialite_osm_overpass(1)"
name: "spatialite_osm_overpass"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_osm_overpass/"
description: "spatialite_osm_overpass – download OSM XML via the Overpass API into a SpatiaLite DB"
---

<p>spatialite_osm_overpass – download OSM XML via the Overpass API into a SpatiaLite DB</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_osm_overpass
[-h] [-d pathname] [-minx coord] [-maxx coord] [-miny coord] [-maxy coord] [-o URL] [-mode mode] [-cs num] [-m] [-jo] [-p]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_osm_overpass</b> is a tool for downloading OSM datasets via the Overpass API into a SpatiaLite DB.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite DB path</dd> 
<dt><b>-minx</b> <i>coord</i>, <b>--bbox-minx</b> <i>coord</i></dt> 
<dd>BoundingBox - west longitude</dd> 
<dt><b>-miny</b> <i>coord</i>, <b>--bbox-miny</b> <i>coord</i></dt> 
<dd>BoundingBox - east longitude</dd> 
<dt><b>-maxx</b> <i>coord</i>, <b>--bbox-maxx</b> <i>coord</i></dt> 
<dd>BoundingBox - south longitude</dd> 
<dt><b>-maxy</b> <i>coord</i>, <b>--bbox-maxy</b> <i>coord</i></dt> 
<dd>BoundingBox - north longitude</dd>
</dl>
<p>you can specify the following options as well</p>
<dl> 
<dt><b>-o</b> <i>URL</i>, <b>--osm-service</b> <i>URL</i></dt> 
<dd>URL of OSM Overpass service: <p>http://overpass-api.de/api (default)</p> <p>http://overpass.osm.rambler.ru/cgi</p> <p>http://api.openstreetmap.fr/oapi</p> </dd> 
<dt><b>-mode</b> <i>mode</i>, <b>--mode</b> <i>mode</i></dt> 
<dd>one of: RAW / MAP (default) / ROAD / RAIL</dd> 
<dt><b>-cs</b> <i>num</i>, <b>--cache-size</b> <i>num</i></dt> 
<dd>DB cache size (how many pages)</dd> 
<dt><b>-m</b>, <b>--in-memory</b></dt> 
<dd>using IN-MEMORY database</dd> 
<dt><b>-jo</b>, <b>--journal-off</b></dt> 
<dd>unsafe (but faster) mode</dd> 
<dt><b>-p</b>, <b>--preserve</b></dt> 
<dd>skipping final cleanup (preserving OSM tables)</dd>
</dl>
