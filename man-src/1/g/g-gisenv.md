---
title: "g.gisenv(1)"
name: "g-gisenv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-gisenv/"
description: "g.gisenv – Outputs and modifies the user’s current GRASS variable settings. Prints all defined GRASS variables if no option is given."
---

<p><i></i><b>g.gisenv</b> - Outputs and modifies the user’s current GRASS variable settings. <br/> Prints all defined GRASS variables if no option is given.</p> <h2>KEYWORDS</h2>
<p>general, settings, variables, scripts</p> <h2>SYNOPSIS</h2>
<p>g.gisenv g.gisenv --help g.gisenv [-sn] [get=variable[,variable,...]] [set="variable=value"] [unset=variable[,variable,...]] [store=string] [separator=character] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-s</b></dt> 
<dd>Use shell syntax (for &quot;eval&quot;)</dd> 
<dt><b>-n</b></dt> 
<dd>Do not use shell syntax</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>get</b>=<i>variable[,</i><i>variable</i>,...]</dt> 
<dd>GRASS variable to get</dd> 
<dt><b>set</b>=<i>&quot;variable=value&quot;</i></dt> 
<dd>GRASS variable to set</dd> 
<dt><b>unset</b>=<i>variable[,</i><i>variable</i>,...]</dt> 
<dd>GRASS variable to unset</dd> 
<dt><b>store</b>=<i>string</i></dt> 
<dd>Where GRASS variable is stored <br/> Options: <i>gisrc, mapset</i> <br/> Default: <i>gisrc</i></dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Separator for multiple GRASS variables <br/> Special characters: pipe, comma, space, tab, newline <br/> Default: <i>newline</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.gisenv</i> outputs and modifies the user’s current GRASS variable settings. When a user runs GRASS, certain variables are set specifying the GRASS data base, project, mapset, peripheral device drivers, etc., being used in the current GRASS session. These variable name settings are recognized as long as the user is running a GRASS session.</p> <h2>OPTIONS</h2>
<p>No prompts are given to the user when running <i>g.gisenv</i>.</p>
<p>If run without arguments, <i>g.gisenv</i> lists all of the user’s current GRASS variable settings. Results are sent to standard output, and may look like this: <br/>
</p>
<pre>GISDBASE=/opt/grassdata/
LOCATION_NAME=nc_spm_08_grass7
MAPSET=/user1
GUI=gui
</pre>
<p>If the user specifies a <b>get=</b><i>variable_name</i> on the command line <br/>
</p>
<pre>g.gisenv MAPSET
</pre><p>only the value for that particular GRASS variable is output to standard output. Possible variable names depend on the user’s system, see variables list for details. Note that the variable names are case-insensitive.</p><p>While other variables may be associated with each GRASS session (e.g., GRASS_GUI, GIS_LOCK, and other variables), those stated below are essential.</p>
<dl> 
<dt><i>GISDBASE</i> </dt> 
<dd>The <i>GISDBASE</i> is a directory in which all users’ GRASS data are stored. Within the <i>GISDBASE</i>, data are segregated into subdirectories (called &quot;projects&quot;) based on the map coordinate system used and the geographic extent of the data. Each &quot;project&quot; directory itself contains subdirectories called &quot;mapsets&quot;; each &quot;mapset&quot; stores &quot;data base elements&quot; - the directories (e.g., the cell, cellhd, vector, etc., directories) in which GRASS data files are actually stored.</dd> 
<dt><i>LOCATION_NAME</i> </dt> 
<dd>The user must choose to work with the data under a single GRASS project (previously called &quot;location&quot;) within any given GRASS session; this project is then called the <i>current GRASS project</i>, and is specified by the variable <i>LOCATION_NAME</i>. The <i>LOCATION_NAME</i> is the GRASS data base location whose data will be affected by any GRASS commands issued during the user’s current GRASS session, and is a subdirectory of the current <i>GISDBASE</i>. Each &quot;project&quot; directory can contain multiple &quot;mapset&quot; directories (including the special mapset <i>PERMANENT</i>). Maps stored under the same GRASS <i>LOCATION_NAME</i> (and/or within the same <i>MAPSET</i>) must use the same coordinate system and typically fall within the boundaries of the same geographic region.</dd> 
<dt><i>MAPSET</i> </dt> 
<dd>Each &quot;mapset&quot; contains a set of maps relevant to the <i>LOCATION_NAME</i> directory in which it appears. Each <i>LOCATION_NAME</i> can contain multiple mapsets. (Mapsets which fall under the same <i>LOCATION_NAME</i> all contain data geographically relevant to the <i>LOCATION_NAME</i>, and all store data in the same map coordinate system. Frequently, maps are placed into different mapsets to distinguish file ownership - e.g., each user might have one or more own mapset(s), storing any maps that the user has created and/or are relevant to the own work.) During each GRASS session, the user must choose one mapset to be the <i>current mapset</i>; the current mapset setting is given by <i>MAPSET</i>, and is a subdirectory of <i>LOCATION_NAME</i>. During a single GRASS session, the user can use available data in any of the mapsets stored under the current <i>LOCATION_NAME</i> directory that are in the user’s mapset search path and accessible by the user. However, within a single GRASS session, the user only has <i>write</i> access to data stored under the <i>current mapset</i> (specified by the variable <i>MAPSET</i>).</dd>
</dl>
<p>Each &quot;mapset&quot; stores GRASS data base elements (i.e., the directories in which GRASS data files are stored). Any maps created or modified by the user in the current GRASS session will be stored here. The <i>MAPSET</i> directory <i>PERMANENT</i> is generally reserved for the set of maps that form the base set for all users working under each <i>LOCATION_NAME</i>.</p>
<p>Once within a GRASS session, GRASS users have access only to the data under a single GRASS data base directory (the <i>current GRASS data</i> <i>base</i>, specified by the variable <i>GISDBASE</i>), and to a single GRASS project directory (the <i>current project</i>, specified by the variable <i>LOCATION_NAME</i>). Within a single session, the user may only <i>modify</i> the data in the <i>current mapset</i> (specified by the variable <i>MAPSET</i>), but may <i>use</i> data available under other mapsets under the same <i>LOCATION_NAME</i>.</p>
<p>All of these names must be legal names on the user’s current system.</p>
<p>The full path to the current mapset is determined from <i>GISDBASE</i>, <i>LOCATION_NAME</i>, <i>MAPSET</i> variables, in the example above: /opt/grassdata/spearfish/PERMANENT. The full path can be printed using <i>g.gisenv</i> by providing multiple variables: <br/>
</p>
<pre>g.gisenv get=GISDBASE,LOCATION_NAME,MAPSET sep=’/’
/opt/grassdata/nc_spm_08_grass7/user1
</pre> <h2>NOTES</h2>
<p>The output from <i>g.gisenv</i> when invoked without arguments is directly usable by Bash. The following command will cast each variable into the UNIX environment: <br/>
</p>
<pre>eval `g.gisenv`
</pre>
<p>This works only for <i>Bash</i>, <i>sh</i>, <i>ksh</i>, etc. The format of the output is not compatible with some other UNIX shells.</p>
<p>By default the GRASS variables are stored in <i>gisrc</i> file (defined by environmental variable <i>GISRC</i>). If <b>store=mapset</b> is given then the variables are stored in &lt;gisdbase&gt;/&lt;project&gt;/&lt;mapset&gt;/VAR after the current GRASS session is closed.</p> <h2>EXAMPLES</h2> <h3>Cache for raster operations</h3>
<p>The maximum memory to be used, i.e. the cache size for raster rows, is set to 300 MB by default (GRASS variable <i>MEMORYMB</i>). To speed up raster operations, it is recommended to increase this setting if enough RAM is available. It is important to note that parallel processes will each consume this amount of RAM. Set the maximum memory to be used (in MB), i.e. the cache size for raster rows: <br/>
</p>
<pre># set to 6 GB (default: 300 MB)
g.gisenv set=&quot;MEMORYMB=6000&quot;
</pre> <h3>Number of threads for parallel computing</h3>
<p>Set the number of threads for parallel computing: <br/>
</p>
<pre># set to use 12 threads (default: 1)
g.gisenv set=&quot;NPROCS=12&quot;
</pre> <h3>GRASS Debugging</h3>
<p>To print debugging messages, the variable <i>DEBUG</i> must be set to level equal or greater than 0: <br/>
</p>
<pre>g.gisenv set=&quot;DEBUG=3&quot;
</pre>
<p>Levels: (recommended levels)</p> <ul> <li>0 - silence</li> <li>1 - message is printed once or few times per module</li> <li>3 - each row (raster) or line (vector)</li> <li>5 - each cell (raster) or point (vector)</li>
</ul><p>To disable debugging messages:
</p><pre>g.gisenv unset=&quot;DEBUG&quot;
</pre>
<p>The variable DEBUG controls debugging messages from GRASS libraries and modules.</p>
<p>Similarly <i>WX_DEBUG</i> controls debugging messages from wxGUI.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.access,</i> <i>g.filename,</i> <i>g.findfile,</i> <i>g.mapsets</i> <i></i></p>
<p>See also list of selected GRASS gisenv variables</p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: g.gisenv source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
