---
title: "r.in.mat(1)"
name: "r-in-mat"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-mat/"
description: "r.in.mat – Imports a binary MAT-File(v4) to a GRASS raster."
---

<p><i></i><b>r.in.mat</b> - Imports a binary MAT-File(v4) to a GRASS raster.</p> <h2>KEYWORDS</h2>
<p>raster, import</p> <h2>SYNOPSIS</h2>
<p>r.in.mat r.in.mat --help r.in.mat input=name [output=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>Name of input MAT-File(v4)</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output raster map (override)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.in.mat</i> will import a GRASS raster map from a Version 4 MAT-File which was created with Matlab or Octave. Attributes such as map title and bounds will also be imported if they exist. <br/> Specifically, the following array variables will be read: <br/>
</p> <ul> <li><b> map_data</b></li> <li><b> map_name</b></li> <li><b> map_title</b></li> <li><b> map_northern_edge</b></li> <li><b> map_southern_edge</b></li> <li><b> map_eastern_edge</b></li> <li><b> map_western_edge</b></li>
</ul><p>Any other variables in the MAT-file will be simply skipped over.
<br/>
The ’<b>map_name</b>’ variable is optional, if it exists, and is valid, the new map will be thus named. If it doesn’t exist or a name is specified with the <b>output=</b> option, the raster map’s name will be set to &quot;MatFile&quot; or the name specified respectively. (maximum 64 characters; normal GRASS naming rules apply)
<br/>
The ’<b>map_title</b>’ variable is optional, the map’s title is set if it exists.
<br/>
The ’<b>map_northern_edge</b>’ and like variables are mandatory unless the user is importing to a &quot;XY&quot; non-georeferenced project (e.g. imagery data). Latitude and longitude values should be in decimal form.</p><h2>NOTES</h2>
<p><i>r.in.mat</i> imports a Version 4 MAT-File. These files can be successfully created with more modern versions of Matlab and Octave (see &quot;EXAMPLES&quot; below). <br/> Everything should be Endian safe, so the file to be imported can be simply copied between different system architectures without binary translation (caveat: see &quot;TODO&quot; below). <br/> As there is no IEEE value for NaN in integer arrays, GRASS’s null value may be used to represent it within these maps. Usually Matlab will save any integer based matrix with NaN values as a double-precision floating point array, so this usually isn’t an issue. To save space, once the map is loaded into GRASS you can convert it back to an integer map with the following command: <br/>
</p>
<pre>r.mapcalc &quot;int_map = int(MATFile_map)&quot;
</pre>
<p>NaN values in either floating point or double-precision floating point matrices should translate into null values as expected. <br/> <i>r.in.mat</i> must load the entire map array into memory before writing, therefore it might have problems with <i>huge</i> arrays. (a 3000x4000 DCELL map uses about 100mb RAM) <br/> GRASS defines its map bounds at the outer-edge of the bounding cells, not at the coordinates of their centroids. Thus, the following Matlab commands may be used to determine and check the map’s resolution information will be correct: <br/>
</p>
<pre>    [rows cols] = size(map_data)
    x_range = map_eastern_edge - map_western_edge
    y_range = map_northern_edge - map_southern_edge
    ns_res = y_range/rows
    ew_res = x_range/cols
</pre><p>Remember Matlab arrays are referenced as (row,column), i.e. (y,x). <br/> In addition, <i>r.in.mat</i> and <i>r.out.mat</i> make for a nice binary container format for transferring georeferenced maps around, even if you don’t use Matlab or Octave.</p> <h2>EXAMPLES</h2>
<p>In Matlab, save with: <br/>
</p>
<pre>save filename.mat map_* -v4
</pre>
<p>In Octave, save with: <br/>
</p>
<pre>save -mat4-binary filename.mat map_*
</pre> <h2>TODO</h2>
<p>Robust support for mixed-Endian importation. <i>(This is a work in progress, please help by reporting any failures to the</i> <i>GRASS bug tracking system</i>; <br/> Add support for importing map history, category information, color map, etc. if they exist. <br/> Option to import a version 5 MAT-File, with map and support information stored in a single structured array.</p> <h2>KNOWN ISSUES</h2>
<p>If you encounter any problems, please contact the GRASS Development Team.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.out.mat,</i> <i>r.in.ascii,</i> <i>r.in.bin,</i> <i>r.mapcalc,</i> <i>r.null.</i> <i></i></p>
<p><i></i> <i>The Octave project</i> <i></i></p> <h2>AUTHOR</h2>
<p>Hamish Bowman <br/> <i></i> <i>Department of Marine Science</i> <br/> University of Otago <br/> New Zealand</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.mat source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
