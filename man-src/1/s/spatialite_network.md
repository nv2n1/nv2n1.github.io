---
title: "spatialite_network(1)"
name: "spatialite_network"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spatialite_network/"
description: "spatialite_network – analysis/validation tool for topological networks"
---

<p>spatialite_network – analysis/validation tool for topological networks</p> <h2>SYNOPSIS</h2>
<pre><code>spatialite_network
[-h] [-d pathname] [-T table_name] [-f col_name] [-t col_name] [-g col_name] [-c col_name] [--a-star-supported | --a-star-excluded] [-n col_name] [--bidirectional | --unidirectional [--oneway-tofrom col_name] [--oneway-fromto col_name] ] [-o table_name] [--overwrite-output]</code></pre><h2>DESCRIPTION</h2>
<p><b>spatialite_network</b> is an analysis / validation tool for topological networks</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show help message</dd> 
<dt><b>-d</b> <i>pathname</i>, <b>--db-path</b> <i>pathname</i></dt> 
<dd>the SpatiaLite db path</dd> 
<dt><b>-T</b> <i>table_name</i>, <b>--table</b> <i>table_name</i></dt> 
<dd>the db table to be validated</dd> 
<dt><b>-f</b> <i>col_name</i>, <b>--from-column</b> <i>col_name</i></dt> 
<dd>the column for FromNode</dd> 
<dt><b>-t</b> <i>col_name</i>, <b>--to-column</b> <i>col_name</i></dt> 
<dd>the column for ToNode</dd> 
<dt><b>-g</b> <i>col_name</i>, <b>--geometry-column</b> <i>col_name</i></dt> 
<dd>the column for Geometry</dd> 
<dt><b>-c</b> <i>col_name</i>, <b>--cost-column</b> <i>col_name</i></dt> 
<dd>the column for Cost <p>if omitted, GLength(g) will be used by default</p> </dd> 
<dt><b>--a-star-supported</b></dt> 
<dd>support the A* algorithm (default)</dd> 
<dt><b>--a-star-excluded</b></dt> 
<dd>no support for the A* algorithm</dd> 
<dt><b>-n</b> <i>col_name</i>, <b>--name-column</b> <i>col_name</i></dt> 
<dd>the column for RoadName</dd> 
<dt><b>--bidirectional</b></dt> 
<dd>assume bidirectional arcs (default)</dd> 
<dt><b>--unidirectional</b></dt> 
<dd>don't assume bidirectional arcs <p>if *bidirectional* each arc connecting FromNode to ToNode is implicitly connecting ToNode to FromNode as well; in this case you can select the following further options: <b>--oneway-tofrom</b> &amp; <b>--oneway-fromto</b></p> </dd> 
<dt><b>--oneway-tofrom</b> <i>col_name</i></dt> 
<dd>OneWay To-&gt;From column name</dd> 
<dt><b>--oneway-fromto</b> <i>col_name</i></dt> 
<dd>OneWay From-&gt;To column name <p>both columns are expected to contain BOOLEAN values [1-0]; 1 means that the arc connection in the given direction is valid, otherwise 0 means a forbidden connection</p> </dd> 
<dt><b>-o</b> <i>table_name</i>, <b>--output-table</b> <i>table_name</i></dt> 
<dd>create a permanent NETWORK-DATA table</dd> 
<dt><b>--overwrite-output</b></dt> 
<dd>drop and recreate <i>table_name</i> if it exists</dd>
</dl>
