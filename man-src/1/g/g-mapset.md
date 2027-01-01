---
title: "g.mapset(1)"
name: "g-mapset"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-mapset/"
description: "g.mapset – Changes or reports current mapset. Optionally, creates new mapset or lists available mapsets in given project (location)."
---

<p><i></i><b>g.mapset</b> - Changes or reports current mapset. <br/> Optionally, creates new mapset or lists available mapsets in given project (location).</p> <h2>KEYWORDS</h2>
<p>general, settings, project</p> <h2>SYNOPSIS</h2>
<p>g.mapset g.mapset --help g.mapset [-clp] mapset=name [project=name] [dbase=path] format=name [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Create mapset if it doesn’t exist</dd> 
<dt><b>-l</b></dt> 
<dd>List available mapsets and exit</dd> 
<dt><b>-p</b></dt> 
<dd>Print current mapset and exit</dd> 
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
<dt><b>mapset</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of mapset (default: current search path) <br/> Name of mapset where to switch</dd> 
<dt><b>project</b>=<i>name</i></dt> 
<dd>Project (location) name <br/> Project name (not path to project)</dd> 
<dt><b>dbase</b>=<i>path</i></dt> 
<dd>GRASS database directory <br/> Default: path to the current GRASS database</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.mapset</i> changes the current working mapset, project (formerly known as location), or GISDBASE (directory with one or more projects).</p>
<p>With <i>g.mapset</i>, the shell history (i.e. .bash_history file of the initial project will be used to record the command history.</p> <h2>NOTES</h2>
<p>By default, the shell continues to use the history for the old mapset. To change this behaviour the history can be switched to record in the new mapset’s history file as follows: <br/>
</p>
<pre># bash example
history -w
history -r /&quot;$GISDBASE/$LOCATION/$MAPSET&quot;/.bash_history
HISTFILE=/&quot;$GISDBASE/$LOCATION/$MAPSET&quot;/.bash_history
</pre> <h2>EXAMPLES</h2> <h3>Print the name of the current mapset</h3>
<p>To print the name of the current mapset, use the <b>-p</b> command as shown below: <br/>
</p>
<pre>g.mapset -p
</pre> <h3>List available mapsets</h3>
<p>To list available mapsets, use the <b>-l</b> command as shown below: <br/>
</p>
<pre>g.mapset -l
</pre>
<p>This should list all the mapsets, such as: &quot;landsat new PERMANENT user1.&quot;</p> <h3>Change the current mapset</h3>
<p>To change the current mapset to &quot;user1&quot; use the following command: <br/>
</p>
<pre>g.mapset mapset=user1 project=nc_spm_08_grass7
</pre>
<p>You should receive the following message: &quot;Mapset switched. Your shell continues to use the history for the old mapset.&quot;</p> <h3>Create a new mapset</h3>
<p>To create a new mapset, use the <b>-c</b> tag as shown below: <br/>
</p>
<pre>g.mapset -c mapset=new project=nc_spm_08_grass7
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.gisenv,</i> <i>g.mapsets</i> <i></i></p> <h2>AUTHOR</h2>
<p>Radim Blazek</p> <h2>SOURCE CODE</h2>
<p>Available at: g.mapset source code (history)</p>
<p>Latest change: Monday Oct 13 16:40:43 2025 in commit: ae1f0dd12744249f59f72f6779bd9612fc17a00e</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
