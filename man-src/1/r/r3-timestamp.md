---
title: "r3.timestamp(1)"
name: "r3-timestamp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r3-timestamp/"
description: "r3.timestamp – Modifies a timestamp for a 3D raster map. Print/add/remove a timestamp for a 3D raster map."
---

<p><i></i><b>r3.timestamp</b> - Modifies a timestamp for a 3D raster map. <br/> Print/add/remove a timestamp for a 3D raster map.</p> <h2>KEYWORDS</h2>
<p>raster3d, metadata, timestamp, time, voxel</p> <h2>SYNOPSIS</h2>
<p>r3.timestamp r3.timestamp --help r3.timestamp map=name [date=timestamp] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of 3D raster map</dd> 
<dt><b>date</b>=<i>timestamp</i></dt> 
<dd>Datetime, datetime1/datetime2, or none</dd>
</dl><h2>DESCRIPTION</h2>
<p>This command has 2 modes of operation. If no <b>date</b> argument is supplied, then the current timestamp for the 3D raster map is printed. If a date argument is specified, then the timestamp for the 3D raster map is set to the specified date(s). See examples below.</p>
<p>See TIMESTAMP FORMAT description for details.</p> <h2>NOTES</h2>
<p>Strings containing spaces should be quoted. For specifying a range of time, the two timestamps should be separated by a forward slash. To remove the timestamp from a 3D raster map, use <b>date=none</b>.</p> <h2>EXAMPLES</h2>
<p>Prints the timestamp for the &quot;soils&quot; 3D raster map. If there is no timestamp for soils, nothing is printed. If there is a timestamp, one or two lines are printed, depending on if the timestamp for the map consists of a single date or two dates (ie start and end dates). <br/>
</p>
<pre>r3.timestamp map=soils
</pre>
<p>Sets the timestamp for &quot;soils&quot; to the single date &quot;15 sep 1987&quot;. <br/>
</p>
<pre>r3.timestamp map=soils date=’15 sep 1987’
</pre>
<p>Sets the timestamp for &quot;soils&quot; to have the start date &quot;15 sep 1987&quot; and the end date &quot;20 feb 1988&quot;. <br/>
</p>
<pre>r3.timestamp map=soils date=’15 sep 1987/20 feb 1988’
</pre>
<p>Sets the timestamp for &quot;soils&quot; to have the start date &quot;18 feb 2005 10:30:00&quot; and the end date &quot;20 jul 2007 20:30:00&quot;. <br/>
</p>
<pre>r3.timestamp map=soils date=’18 feb 2005 10:30:00/20 jul 2007 20:30:00’
</pre>
<p>Removes the timestamp for the &quot;soils&quot; 3D raster map. <br/>
</p>
<pre>r3.timestamp map=soils date=none
</pre> <h2>KNOWN ISSUES</h2>
<p>Spaces in the timestamp value are required.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r3.info,</i> <i>r.timestamp,</i> <i>v.timestamp</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Pelizzari <br/> Lockheed Martin Space Systems <br/> based on r.timestamp by Michael Shapiro, <br/> U.S. Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r3.timestamp source code (history)</p>
<p>Latest change: Friday Mar 07 07:39:48 2025 in commit: e1e37d87e78212dfcf4c97aaf32c54042adbd2b0</p>
<p>Main index | 3D raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
