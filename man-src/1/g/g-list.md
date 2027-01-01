---
title: "g.list(1)"
name: "g-list"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-list/"
description: "g.list – Lists available GRASS data base files of the user-specified data type optionally using the search pattern."
---

<p><i></i><b>g.list</b> - Lists available GRASS data base files of the user-specified data type optionally using the search pattern.</p> <h2>KEYWORDS</h2>
<p>general, map management, list, search</p> <h2>SYNOPSIS</h2>
<p>g.list g.list --help g.list [-iretmpf] type=datatype[,datatype,...] [pattern=string] [exclude=string] [mapset=name[,name,...]] [separator=character] [region=name] [output=name] [format=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Ignore case</dd> 
<dt><b>-r</b></dt> 
<dd>Use basic regular expressions instead of wildcards</dd> 
<dt><b>-e</b></dt> 
<dd>Use extended regular expressions instead of wildcards</dd> 
<dt><b>-t</b></dt> 
<dd>Print data types</dd> 
<dt><b>-m</b></dt> 
<dd>Print fully-qualified map names (including mapsets)</dd> 
<dt><b>-p</b></dt> 
<dd>Pretty printing in human readable format [deprecated] <br/> This flag is deprecated and will be removed in a future release. The plain format will become the default. Use format=&quot;plain&quot; to set it explicitly in a script.</dd> 
<dt><b>-f</b></dt> 
<dd>Verbose listing (also list map titles) [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use the type-specific tool to obtain metadata, such as r.info and v.info.</dd> 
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
<dt><b>type</b>=<i>datatype[,</i><i>datatype</i>,...] <b>[required]</b></dt> 
<dd>Data type(s) <br/> Options: <i>raster, raster_3d, vector, label, region, group, all</i> <br/> <b>raster</b>: raster map(s) <br/> <b>raster_3d</b>: 3D raster map(s) <br/> <b>vector</b>: vector map(s) <br/> <b>label</b>: paint label file(s) <br/> <b>region</b>: region definition(s) <br/> <b>group</b>: imagery group(s) <br/> <b>all</b>: all types</dd> 
<dt><b>pattern</b>=<i>string</i></dt> 
<dd>Map name search pattern (default: all)</dd> 
<dt><b>exclude</b>=<i>string</i></dt> 
<dd>Map name exclusion pattern (default: none)</dd> 
<dt><b>mapset</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of mapset to list (default: current search path) <br/> ’.’ for current mapset; ’*’ for all mapsets in location</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>newline</i></dd> 
<dt><b>region</b>=<i>name</i></dt> 
<dd>Name of saved region for map search (default: not restricted) <br/> ’.’ for current region; ’*’ for default region</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output file <br/> If not given or ’-’ then standard output</dd> 
<dt><b>format</b>=<i>name</i></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.list</i> searches for data files matching a pattern given by wildcards or POSIX Extended Regular Expressions.</p> <h2>NOTES</h2>
<p>The output of <i>g.list</i> may be useful for other programs’ parameter input (e.g. time series for <i>r.series</i>) when used with <i>separator=comma</i>.</p> <h2>EXAMPLES</h2>
<p>List all raster maps as continuous, sorted list: <br/>
</p>
<pre>g.list type=rast
</pre>
<p>List all vector maps as continuous, sorted list with MAPSET info (i.e. fully-qualified map names): <br/>
</p>
<pre>g.list type=vector -m
</pre>
<p>List all raster and vector maps ordered by mapset: <br/>
</p>
<pre>g.list type=raster -p
</pre>
<p>List all raster and vector maps as continuous, sorted list: <br/>
</p>
<pre>g.list type=rast,vect
</pre>
<p>List all available GRASS data base files: <br/>
</p>
<pre>g.list type=all
</pre> <h3>Mapset search path</h3>
<p>If <b>mapset</b> is not specified, then <i>g.list</i> searches for data files in the mapsets that are included in the search path (defined by <i>g.mapsets</i>). See g.mapsets -p. <br/>
</p>
<pre>g.list rast -p
raster map(s) available in mapset &lt;user1&gt;:
dmt
...
raster map(s) available in mapset &lt;PERMANENT&gt;:
aspect
...
</pre>
<p>Option <b>mapset</b>=. (one dot) lists only data files from the current mapset: <br/>
</p>
<pre>g.list rast mapset=.
...
</pre>
<p>Similarly, <b>mapset</b>=* (one asterisk) prints data files from all available mapsets also including those that are not listed in the current search path (see g.mapsets -l). <br/>
</p>
<pre>g.list rast mapset=* -p
raster map(s) available in mapset &lt;landsat&gt;:
lsat5_1987_10
...
raster map(s) available in mapset &lt;user1&gt;:
dmt
...
raster map(s) available in mapset &lt;PERMANENT&gt;:
aspect
...
</pre> <h3>Wildcards</h3>
<p>List all vector maps starting with letter &quot;r&quot;: <br/>
</p>
<pre>g.list type=vector pattern=&quot;r*&quot;
</pre>
<p>List all vector maps starting with letter &quot;r&quot; or &quot;a&quot;: <br/>
</p>
<pre>g.list type=vector pattern=&quot;[ra]*&quot;
</pre>
<p>List all raster maps starting with &quot;soil_&quot; or &quot;landuse_&quot;: <br/>
</p>
<pre>g.list type=raster pattern=&quot;{soil,landuse}_*&quot;
</pre>
<p>List certain raster maps with one variable character/number: <br/>
</p>
<pre>g.list type=raster pattern=&quot;N45E00?.meters&quot;
</pre>
<p>Use of <b>exclude</b> parameter: <br/>
</p>
<pre># without exclude:
  g.list rast pat=&quot;r*&quot; mapset=PERMANENT
  railroads
  roads
  rstrct.areas
  rushmore
# exclude only complete word(s):
  g.list rast pat=&quot;r*&quot; exclude=roads mapset=PERMANENT
  railroads
  rstrct.areas
  rushmore
# exclude with wildcard:
  g.list rast pat=&quot;r*&quot; exclude=&quot;*roads*&quot; mapset=PERMANENT
  rstrct.areas
  rushmore
</pre> <h3>Regular expressions</h3>
<p>List all soil maps starting with &quot;soils&quot; in their name: <br/>
</p>
<pre>g.list -r type=raster pattern=’^soils’
</pre>
<p>List &quot;tmp&quot; if &quot;tmp&quot; raster map exists: <br/>
</p>
<pre>g.list -r type=raster pattern=’^tmp$’
</pre>
<p>List &quot;tmp0&quot; ...&quot;tmp9&quot; if corresponding vector map exists (each map name linewise): <br/>
</p>
<pre>g.list -r type=vector pattern=’^tmp[0-9]$’
</pre>
<p>List &quot;tmp0&quot;...&quot;tmp9&quot; if corresponding vector map exists (each map name comma separated): <br/>
</p>
<pre>g.list -r type=vector separator=comma pattern=’^tmp[0-9]$’
</pre> <h3>Extended regular expressions</h3>
<p>List all precipitation maps for the years 1997-2012, comma separated: <br/>
</p>
<pre>g.list -e type=raster separator=comma pattern=&quot;precip_total.(199[7-9]|200[0-9]|201[0-2]).sum&quot;
</pre> <h3>Maps whose region overlaps with a saved region</h3>
<p>List all raster maps starting with &quot;tmp_&quot; whose region overlaps with the region of &quot;test&quot; raster map: <br/>
</p>
<pre>g.region raster=test save=test_region
g.list type=raster pattern=’tmp_*’ region=test_region
</pre>
<p>List &quot;tmp0&quot;...&quot;tmp9&quot; vector maps whose region overlaps with the current region: <br/>
</p>
<pre>g.list -r type=vector pattern=’^tmp[0-9]$’ region=.
</pre>
<p>List all raster and vector maps whose region overlaps with the default region of the PERMANENT mapset in the current project (DEFAULT_WIND): <br/>
</p>
<pre>g.list type=rast,vect region=*
</pre>
<p>Note that, without region=*, g.list type=rast,vect simply lists all available raster and vector maps from the current search path regardless of their region.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.series,</i> <i>t.list,</i> <i>t.rast.list,</i> <i>t.vect.list</i> <i></i></p>
<p>Regular expressions (aka regex) - from Wikipedia, the free encyclopedia</p> <h2>AUTHOR</h2>
<p>Huidae Cho <br/> grass4u@gmail.com <br/> based on general/manage/cmd/list.c by Michael Shapiro</p> <h2>SOURCE CODE</h2>
<p>Available at: g.list source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
