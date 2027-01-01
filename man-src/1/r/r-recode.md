---
title: "r.recode(1)"
name: "r-recode"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-recode/"
description: "r.recode – Recodes categorical raster maps."
---

<p><i></i><b>r.recode</b> - Recodes categorical raster maps.</p> <h2>KEYWORDS</h2>
<p>raster, recode categories, reclassification</p> <h2>SYNOPSIS</h2>
<p>r.recode r.recode --help r.recode [-ad] input=name output=name rules=name [title=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Align the current region to the input raster map</dd> 
<dt><b>-d</b></dt> 
<dd>Force output to ’double’ raster map type (DCELL)</dd> 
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
<dd>Name of raster map to be recoded</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>rules</b>=<i>name</i> <b>[required]</b></dt> 
<dd>File containing recode rules <br/> ’-’ for standard input</dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title for output raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.recode</i> creates an output raster map by recoding input raster map based on recode <b>rules</b>. A <b>title</b> for the output raster map may be (optionally) specified by the user.</p>
<p>The recode rules can be read from standard input (i.e., from the keyboard, redirected from a file, or piped through another program) by entering <b>rules=-</b>.</p>
<p>Rules are defined in one of these formats: <br/>
</p>
<pre>old_low:old_high:new_low:new_high
old_low:old_high:new_val  (i.e. new_high == new_low)
*:old_val:new_val         (interval [inf, old_val])
old_val:*:new_val         (interval [old_val, inf])
</pre>
<p><i>r.recode</i> is loosely based on <i>r.reclass</i> and uses the GRASS Reclass Library to convert the rasters. It has routines for converting to every possible combination of raster (eg. CELL to DCELL, DCELL to FCELL, etc). Standard floating point raster precision is float (FCELL), with <b>-d</b> double precision (DCELL) will be written.</p>
<p>There are four basic routines that it accepts:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>old-low to old-high is reclassed to new-low to new high , where the user provides all four values. The program figures on the fly what type of raster should be created.</dd> 
<dt><b>2</b></dt> 
<dd>old-low to old-high is reclassed to a single new value. Anything outside the range is null.</dd> 
<dt><b>3</b></dt> 
<dd>* to old-high will reclass everything less than old-high to a single new value.</dd> 
<dt><b>4</b></dt> 
<dd>old-low to * will reclass everything greater than old-low to a single new value.</dd>
</dl>
<p>These four sets of arguments can be given on the command line, or piped via stdin or a file. More than one set of arguments is accepted.</p> <h2>EXAMPLES</h2> <h3>Map type conversion</h3>
<p>To simply convert a raster between formats (eg. int to float) the user would use the first argument. For example <br/>
</p>
<pre>10:1500:0.1:15.0
</pre>
<p>would convert an input raster map with range between 10 and 1500 to a float raster raster with range between 0.1 and 15.0.</p> <h3>Value replacement</h3>
<p><i>r.recode</i> can be used to replace existing cell values by others. The formatting is as described above. In following example the values 1, 2 and 3 are replaced by 1.1, 7.5 resp. 0.4: <br/>
</p>
<pre>r.recode input=oldmap output=newmap rules=- &lt;&lt; EOF
1:1:1.1:1.1
2:2:7.5:7.5
3:3:0.4:0.4
EOF
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.reclass</i> <i></i></p> <h2>AUTHOR</h2>
<p>CERL</p> <h2>SOURCE CODE</h2>
<p>Available at: r.recode source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
