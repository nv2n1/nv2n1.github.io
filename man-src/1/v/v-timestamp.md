---
title: "v.timestamp(1)"
name: "v-timestamp"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-timestamp/"
description: "v.timestamp – Modifies a timestamp for a vector map. Print/add/remove a timestamp for a vector map."
---

<p><i></i><b>v.timestamp</b> - Modifies a timestamp for a vector map. <br/> Print/add/remove a timestamp for a vector map.</p> <h2>KEYWORDS</h2>
<p>vector, metadata, timestamp, time</p> <h2>SYNOPSIS</h2>
<p>v.timestamp v.timestamp --help v.timestamp map=name [layer=string] [date=timestamp] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>1</i></dd> 
<dt><b>date</b>=<i>timestamp</i></dt> 
<dd>Datetime, datetime1/datetime2, or ’none’ to remove <br/> Format: ’15 jan 1994’ (absolute) or ’2 years’ (relative)</dd>
</dl><h2>DESCRIPTION</h2>
<p>This command has 2 modes of operation. If no <b>date</b> argument is supplied, then the current timestamp for the vector map is printed. If a date argument is specified, then the timestamp for the vector map is set to the specified date(s). See examples below.</p>
<p>See TIMESTAMP FORMAT description for details.</p> <h2>NOTES</h2>
<p>Strings containing spaces should be quoted. For specifying a range of time, the two timestamps should be separated by a forward slash. To remove the timestamp from a vector map, use <b>date=none</b>.</p> <h2>EXAMPLES</h2>
<p>Prints the timestamp for the &quot;lidar&quot; vector map. If there is no timestamp for &quot;lidar&quot;, nothing is printed. If there is a timestamp, one or two time strings are printed, depending on if the timestamp for the map consists of a single date or two dates (ie start and end dates). <br/>
</p>
<pre>v.timestamp map=lidar
</pre>
<p>Sets the timestamp for &quot;lidar&quot; to the single date &quot;15 sep 1987&quot;. <br/>
</p>
<pre>v.timestamp map=lidar date=’15 sep 1987’
</pre>
<p>Sets the timestamp for &quot;lidar&quot; to have the start date &quot;15 sep 1987&quot; and the end date &quot;20 feb 1988&quot;. <br/>
</p>
<pre>v.timestamp map=lidar date=’15 sep 1987/20 feb 1988’
</pre>
<p>Removes the timestamp for the &quot;lidar&quot; vector map. <br/>
</p>
<pre>v.timestamp map=lidar date=none
</pre> <h2>KNOWN ISSUES</h2>
<p>Spaces in the timestamp value are required.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>v.info,</i> <i>r.timestamp,</i> <i>r3.timestamp</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: v.timestamp source code (history)</p>
<p>Latest change: Saturday Mar 29 14:59:39 2025 in commit: 0bfa813b5cbca759cc4dbf4f5057354ccb94c8bf</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
