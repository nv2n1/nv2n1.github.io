---
title: "g.findfile(1)"
name: "g-findfile"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-findfile/"
description: "g.findfile – Searches for GRASS data base files and sets variables for the shell."
---

<p><i></i><b>g.findfile</b> - Searches for GRASS data base files and sets variables for the shell.</p> <h2>KEYWORDS</h2>
<p>general, map management, scripts</p> <h2>SYNOPSIS</h2>
<p>g.findfile g.findfile --help g.findfile [-nlt] element=string file=string [mapset=string] format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-n</b></dt> 
<dd>Do not add quotes <br/> Ignored when format is set to JSON</dd> 
<dt><b>-l</b></dt> 
<dd>List available elements and exit</dd> 
<dt><b>-t</b></dt> 
<dd>Return code 0 when file found, 1 otherwise <br/> Behave like the test utility, 0 for true, 1 for false, no output</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>element</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of an element</dd> 
<dt><b>file</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of an existing map</dd> 
<dt><b>mapset</b>=<i>string</i></dt> 
<dd>Name of a mapset (default: search path) <br/> ’.’ for current mapset</dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>shell, json</i> <br/> Default: <i>shell</i> <br/> <b>shell</b>: shell script style output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.findfile</i> is designed for Bourne shell or Python scripts that need to search for mapset <i>elements</i>, including: raster, vector maps, region definitions and <i>imagery</i> groups.</p>
<p>The list of <b>element</b> names to search for is not fixed; any subdirectory of the mapset directory is a valid <b>element</b> name.</p>
<p>However, the user can find the list of standard GRASS <b>element</b> names in the file $GISBASE/etc/element_list. This is the file which <i>g.remove</i>, <i>g.rename</i> and <i>g.copy</i> use to determine which files need to be deleted/renamed/copied for a given entity type.</p> <h2>NOTES</h2>
<p><i>g.findfile</i> writes four lines to standard output: <br/>
</p>
<pre>name=’<i>file_name</i>’
mapset=’<i>mapset_name</i>’
file=’<i>unix_filename</i>’
fullname=’<i>grass_fullname</i>’
</pre>
<p>The output is <i>Bash</i> commands to set the variable <i>name</i> to the GRASS data base file name, <i>mapset</i> to the mapset in which the file resides, and <i>file</i> to the full UNIX path name for the named file. These variables may be set in the <i>Bash</i> as follows: <br/>
</p>
<pre>eval `g.findfile element=name mapset=name file=name`
</pre> <h2>EXAMPLES</h2> <h3>SHELL</h3>
<p><b>Raster map example:</b> <br/>
</p>
<pre>eval `g.findfile element=cell file=elevation`
</pre>
<p>If the specified file (here: raster map) does not exist, the variables will be set as follows: <br/>
</p>
<pre>name=
mapset=
fullname=
file=
</pre>
<p>The following is a way to test for this case: <br/>
</p>
<pre>if [ ! &quot;$file&quot; ]
then
	exit 1
fi
</pre>
<p><b>Vector map example (including error message):</b> <br/>
</p>
<pre>eval `g.findfile element=vector file=&quot;$G_OPT_V_INPUT&quot;`
if [ ! &quot;$file&quot; ] ; then
   g.message -e &quot;Vector map &lt;$G_OPT_V_INPUT&gt; not found&quot;
   exit 1
fi
</pre> <h3>PYTHON</h3>
<p>See <i>Python</i> <i>Scripting Library</i> for more info.</p>
<p>Note: The Python tab in the <i>wxGUI</i> can be used for entering the following code:</p>

<pre>import grass.script as gcore
gcore.find_file(’elevation’, element = ’cell’)
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.filename,</i> <i>g.gisenv,</i> <i>g.mapsets,</i> <i>g.parser</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: g.findfile source code (history)</p>
<p>Latest change: Monday Nov 03 07:16:48 2025 in commit: c96796774942e46bbababcd652d3986d4e295665</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
