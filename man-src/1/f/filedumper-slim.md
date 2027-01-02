---
title: "filedumper-slim(1)"
name: "filedumper-slim"
section: "1"
letter: "f"
url: "/docs/linux/man/1-filedumper-slim/"
description: "filedumper-slim – dump routino database contents"
---

<p>filedumper-slim – dump routino database contents</p> <h2>SYNOPSIS</h2>
<pre><code>filedumper-slim
[--help] [--dir=dirname] [--prefix=name] [--statistics] [--visualiser --latmin=latmin --latmax=latmax --lonmin=lonmin --lonmax=lonmax --data=data-type ] [--dump [--node=node ...] [--segment=segment ...] [--way=way ...] [--turn-relation=rel ...] [--errorlog=number ...] ] [--dump-osm [--no-super] [--latmin=latmin --latmax=latmax --lonmin=lonmin --lonmax=lonmax ] ] [--dump-visualiser [--data=node&lt;node&gt;] [--data=segment&lt;segment&gt;] [--data=turn-relation&lt;rel&gt;] [--data=errorlog&lt;number&gt;] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>filedumper-slim</b> is used to extract statistics from the <b>routino</b> database, extract particular information for visualisation purposes or for dumping the database contents.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Prints usage information</dd> 
<dt><b>--dir</b>=<i>dirname</i></dt> 
<dd>The directory containing the routing database.</dd> 
<dt><b>--prefix</b>=<i>name</i></dt> 
<dd>The filename prefix for the routing database.</dd> 
<dt><b>--statistics</b></dt> 
<dd>Print statistics about the routing database.</dd> 
<dt><b>--visualiser</b></dt> 
<dd>Extract selected data from the routing database:</dd>
</dl> <dl> 
<dt><b>--latmin</b>=<i>latmin</i></dt> 
<dd>The minimum latitude (degrees N)</dd> 
<dt><b>--latmax</b>=<i>latmax</i></dt> 
<dd>The maximum latitude (degrees N).</dd> 
<dt><b>--lonmin</b>=<i>lonmin</i></dt> 
<dd>The minimum longitude (degrees E).</dd> 
<dt><b>--lonmax</b>=<i>lonmax</i></dt> 
<dd>The maximum longitude (degrees E).</dd> 
<dt><b>--data</b>=<i>data-type</i></dt> 
<dd>The type of data to select. <p><i>data-type</i> can be selected from:</p> <table> <tr> <td>junctions</td> <td>=</td> <td>segment count at each junction.</td> </tr> <tr> <td>super</td> <td>=</td> <td>super-node and super-segments.</td> </tr> <tr> <td>waytype-*</td> <td>=</td> <td>segments of oneway, cyclebothways or roundabout type.</td> </tr> <tr> <td>highway-*</td> <td>=</td> <td>segments of the specified highway type.</td> </tr> <tr> <td>transport-*</td> <td>=</td> <td>segments allowing the specified transport type.</td> </tr> <tr> <td>barrier-*</td> <td>=</td> <td>nodes disallowing the specified transport type.</td> </tr> <tr> <td>turns</td> <td>=</td> <td>turn restrictions.</td> </tr> <tr> <td>speed</td> <td>=</td> <td>speed limits.</td> </tr> <tr> <td>weight</td> <td>=</td> <td>weight limits.</td> </tr> <tr> <td>height</td> <td>=</td> <td>height limits.</td> </tr> <tr> <td>width</td> <td>=</td> <td>width limits.</td> </tr> <tr> <td>length</td> <td>=</td> <td>length limits.</td> </tr> <tr> <td>property-*</td> <td>=</td> <td>segments with the specified property.</td> </tr> <tr> <td>errorlogs</td> <td>=</td> <td>errors logged during parsing.</td> </tr> </table> </dd>
</dl> <dl> 
<dt><b>--dump</b></dt> 
<dd>Dump selected contents of the database.</dd>
</dl> <dl> 
<dt><b>--node</b>=<i>node</i></dt> 
<dd>The node with the selected index.</dd> 
<dt><b>--segment</b>=<i>segment</i></dt> 
<dd>The segment with the selected index.</dd> 
<dt><b>--way</b>=<i>way</i></dt> 
<dd>The way with the selected index.</dd> 
<dt><b>--turn-relation</b>=<i>rel</i></dt> 
<dd>The turn relation with the selected index.</dd> 
<dt><b>--errorlog</b>=<i>number</i></dt> 
<dd>The error log with the selected index. <p>Use 'all' instead of a number to get all of them.</p> </dd>
</dl> <dl> 
<dt><b>--dump-osm</b></dt> 
<dd>Dump all or part of the database as an XML file.</dd>
</dl> <dl> 
<dt><b>--no-super</b></dt> 
<dd>Exclude the super-segments.</dd> 
<dt><b>--latmin</b>=<i>latmin</i></dt> 
<dd>The minimum latitude (degrees N).</dd> 
<dt><b>--latmax</b>=<i>latmax</i></dt> 
<dd>The maximum latitude (degrees N).</dd> 
<dt><b>--lonmin</b>=<i>lonmin</i></dt> 
<dd>The minimum longitude (degrees E).</dd> 
<dt><b>--lonmax</b>=<i>lonmax</i></dt> 
<dd>The maximum longitude (degrees E).</dd>
</dl> <dl> 
<dt><b>--dump-visualiser</b></dt> 
<dd>Dump selected contents of the database in HTML.</dd>
</dl> <dl> 
<dt><b>--data</b>=node&lt;node&gt;</dt> 
<dd>The node with the selected index.</dd> 
<dt><b>--data</b>=segment&lt;segment&gt;</dt> 
<dd>The segment with the selected index.</dd> 
<dt><b>--data</b>=turn-relation&lt;rel&gt;</dt> 
<dd>The turn relation with the selected index.</dd> 
<dt><b>--data</b>=errorlog&lt;number&gt;</dt> 
<dd>The error log with the selected index.</dd>
</dl>
