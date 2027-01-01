---
title: "r.out.mat(1)"
name: "r-out-mat"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-out-mat/"
description: "r.out.mat – Exports a GRASS raster to a binary MAT-File."
---

<p><i></i><b>r.out.mat</b> - Exports a GRASS raster to a binary MAT-File.</p> <h2>KEYWORDS</h2>
<p>raster, export, output</p> <h2>SYNOPSIS</h2>
<p>r.out.mat r.out.mat --help r.out.mat input=name output=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input raster map</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output binary MAT file</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.out.mat</i> will export a GRASS raster map to a MAT-File which can be loaded into Matlab or Octave for plotting or further analysis. Attributes such as map title and bounds will also be exported into additional array variables. <br/> Specifically, the following array variables are created: <br/>
</p> <ul> <li><b> map_data</b></li> <li><b> map_name</b></li> <li><b> map_title</b> (if it exists)</li> <li><b> map_northern_edge</b></li> <li><b> map_southern_edge</b></li> <li><b> map_eastern_edge</b></li> <li><b> map_western_edge</b></li>
</ul><p><br/>
In addition, <i>r.out.mat</i> makes for a nice binary container format for transferring georeferenced maps around, even if you don’t use Matlab or Octave.</p><h2>NOTES</h2>
<p><i>r.out.mat</i> exports a Version 4 MAT-File. These files should successfully load into more modern versions of Matlab and Octave without any problems. <br/> Everything should be Endian safe, so the resultant file can be simply copied between different system architectures without binary translation. <br/> As there is no IEEE value for NaN for integer maps, GRASS’s null value is used to represent it within these maps. You’ll have to do something like this to clean them once the map is loaded into Matlab: <br/>
</p>
<pre>    map_data(find(map_data &lt; -1e9)) = NaN;
</pre>
<p>Null values in maps containing either floating point or double-precision floating point data should translate into NaN values as expected. <br/> <i>r.out.mat</i> must load the entire map into memory before writing, therefore it might have problems with <i>huge</i> maps. (a 3000x4000 DCELL map uses about 100mb RAM) <br/> GRASS defines its map bounds at the outer-edge of the bounding cells, not at the coordinates of their centroids. Thus, the following Matlab commands may be used to determine the map’s resolution information: <br/>
</p>
<pre>    [rows cols] = size(map_data)
    x_range = map_eastern_edge - map_western_edge
    y_range = map_northern_edge - map_southern_edge
    ns_res = y_range/rows
    ew_res = x_range/cols
</pre> <h2>EXAMPLE</h2>
<p>In Matlab, plot with either: <br/>
</p>
<pre>imagesc(map_data), axis equal, axis tight, colorbar
</pre>
<p>or <br/>
</p>
<pre>contourf(map_data, 24), axis ij, axis equal, axis tight, colorbar
</pre> <h2>TODO</h2>
<p>Add support for exporting map history, category information, color map, etc. <br/> Option to export as a version 5 MAT-File, with map and support information stored in a single structured array.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.in.mat</i> <br/> r.out.ascii, r.out.bin <br/> r.null <br/> The Octave project </p> <h2>AUTHOR</h2>
<p>Hamish Bowman <br/> <i></i> <i>Department of Marine Science</i> <br/> University of Otago <br/> New Zealand</p> <h2>SOURCE CODE</h2>
<p>Available at: r.out.mat source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
