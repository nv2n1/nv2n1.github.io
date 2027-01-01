---
title: "v.in.mapgen(1)"
name: "v-in-mapgen"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-in-mapgen/"
description: "v.in.mapgen – Imports Mapgen or Matlab-ASCII vector maps into GRASS."
---

<p><i></i><b>v.in.mapgen</b> - Imports Mapgen or Matlab-ASCII vector maps into GRASS.</p> <h2>KEYWORDS</h2>
<p>vector, import</p> <h2>SYNOPSIS</h2>
<p>v.in.mapgen v.in.mapgen --help v.in.mapgen [-fz] input=name [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Input map is in Matlab format</dd> 
<dt><b>-z</b></dt> 
<dd>Create a 3D vector points map from 3 column Matlab data</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input file in Mapgen/Matlab format</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output vector map (omit for display to stdout)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.in.mapgen</i> allows the user to import Mapgen or Matlab vector maps into GRASS.</p> <h2>NOTES</h2>
<p>This module only imports data into vector lines.</p>
<p>The user can get coastline data in Mapgen or Matlab format from NOAA’s Coastline Extractor at https://www.ngdc.noaa.gov/mgg/shorelines/shorelines.html.</p>
<p>Matlab vector line maps are simply a series of &quot;x y&quot; data points. Lines are separated by a row containing NaN NaN. Output from Matlab with this command: <br/>
</p>
<pre>    save filename.txt arrayname -ASCII
</pre>
<p>The user can import 3D lines from Matlab by exporting a 3 column array and using the <b>-z</b> flag.</p> <h2>SEE ALSO</h2>
<p><i>v.in.ascii</i></p> <h2>AUTHORS</h2>
<p>Based on <i>v.in.mapgen.sh</i> for GRASS 5.0 by Andreas Lange <br/> Rewritten for GRASS 6 by Hamish Bowman</p> <h2>SOURCE CODE</h2>
<p>Available at: v.in.mapgen source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
