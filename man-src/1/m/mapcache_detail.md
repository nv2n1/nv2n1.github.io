---
title: "mapcache_detail(1)"
name: "mapcache_detail"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapcache_detail/"
description: "mapcache_detail – coverage analysis tool for SQLite caches"
---

<p>mapcache_detail – coverage analysis tool for SQLite caches</p> <h2>SYNOPSIS</h2>
<pre><code>mapcache_detail
[options]</code></pre><h2>DESCRIPTION</h2>
<p><b>mapcache_detail</b> is a coverage analysis tool for SQLite caches.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--config</b> <i>file</i></dt> 
<dd>Configuration file (/path/to/mapcache.xml)</dd> 
<dt><b>-D</b>, <b>--dimension</b> <i>DIMENSION_NAME=VALUE</i></dt> 
<dd>Set the value of a dimension: format DIMENSIONNAME=VALUE. Can be used multiple times for multiple dimensions</dd> 
<dt><b>-t</b>, <b>--tileset</b> <i>name</i></dt> 
<dd>Tileset to analyze</dd> 
<dt><b>-g</b>, <b>--grid</b> <i>name</i></dt> 
<dd>Grid to analyze</dd> 
<dt><b>-e</b>, <b>--extent</b> <i>minx,miny,maxx,maxy</i></dt> 
<dd>Extent to analyze: format minx,miny,maxx,maxy. Cannot be used with <b>--ogr-datasource</b></dd> 
<dt><b>-d</b>, <b>--ogr-datasource</b> <i>data source</i></dt> 
<dd>OGR data source to get features from. Cannot be used with <b>--extent</b>.</dd> 
<dt><b>-l</b>, <b>--ogr-layer</b> <i>layer</i></dt> 
<dd>OGR layer inside OGR data source. Cannot be used with <b>--ogr-sql</b>.</dd> 
<dt><b>-w</b>, <b>--ogr-where</b> <i>filter</i></dt> 
<dd>Filter to apply on OGR layer features. Cannot be used with <b>--ogr-sql</b>.</dd> 
<dt><b>-s</b>, <b>--ogr-sql</b> <i>SQL query</i></dt> 
<dd>SQL query to filter inside OGR data source. Cannot be used with <b>--ogr-layer</b> or <b>--ogr-where</b>.</dd> 
<dt><b>-z</b>, <b>--zoom</b> <i>minzoom,maxzoom</i></dt> 
<dd>Set min and max zoom levels to analyze, separated by a comma, eg: 12,15</dd> 
<dt><b>-q</b>, <b>--query</b> <i>value</i></dt> 
<dd>Set query for counting tiles in a rectangle. Default value works with default schema of SQLite caches.</dd> 
<dt><b>-o</b>, <b>--short-output</b></dt> 
<dd>Only existing SQLite files are reported, missing SQLite files are still taken into account for level and global coverage.</dd>
</dl> <h2>EXAMPLE</h2>
<p>Analyze tile coverage of tileset osm with the g grid. Default extent is the whole world and default zoom level is 0:</p>

<pre>        mapcache_detail --config mapcache.xml --tileset osm --grid g
      </pre>
<p>Same as beforehand, with explicit zoom levels 9 to 12 and explicit extent covering Switzerland:</p>

<pre>        mapcache_detail --config mapcache.xml --tileset osm --grid g --zoom 9,12 --extent 663000,5751230,1167680,6075050
      </pre>
