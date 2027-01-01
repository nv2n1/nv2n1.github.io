---
title: "g.filename(1)"
name: "g-filename"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-filename/"
description: "g.filename – Prints GRASS data base file names."
---

<p><i></i><b>g.filename</b> - Prints GRASS data base file names.</p> <h2>KEYWORDS</h2>
<p>general, map management, scripts</p> <h2>SYNOPSIS</h2>
<p>g.filename g.filename --help g.filename [-c] element=string file=string [mapset=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Create element directory in the current mapset <br/> If element directory for database file does not exist, create it</dd> 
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
<dd>Name of a database file</dd> 
<dt><b>mapset</b>=<i>string</i></dt> 
<dd>Name of a mapset (default: current)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.filename</i> is designed for Bourne shell scripts that need to know the full file name, including it’s path, for mapset elements, like raster, vector and site maps, region definitions and imagery groups.</p>
<p>The list of element names to search for is not fixed; any subdirectory of the mapset directory is a valid element name.</p>
<p>However, the user can find the list of standard GRASS element names in the file $GISBASE/etc/element_list. This is the file which g.remove/g.rename/g.copy use to determine which files need to be deleted/renamed/copied for a given entity type.</p> <h2>OUTPUT</h2>
<p><i>g.filename</i> writes one line to standard output: <br/> file=’<i>full_file_pathname’</i> The output is a <i>/bin/sh</i> command to set the variable specified by the file <i>name</i> to the full UNIX path name for the data base file. This variable may be set in the <i>/bin/sh</i> as follows: <br/>
</p>
<pre>eval `g.filename element=name mapset=name file=name`
</pre> <h2>NOTES</h2>
<p>This module generates the filename, but does not care if the file (or mapset or element) exists or not. This feature allows shell scripts to create new data base files as well as use existing ones.</p>
<p>If the mapset is the current mapset, <i>g.filename</i> can automatically create the <i>element</i> specified if it doesn’t already exist when <b>-c</b> flag is used. This makes it easy to add new files to the data base without having to worry about the existence of the required data base directories. (This program will not create a new mapset, however, if that specified does not currently exist.)</p>
<p>This module should not be used to create directories which are at the level of what this module refer to as files, i.e., directory which carries a name specified by a user (such as vector map directories) should not be created using this module. Standard library functions coming with any given language are a more appropriate tool for that.</p>
<p>The program exits with a 0 if everything is ok; it exits with a non-zero value if there is an error, in which case file=<i>’full_file_pathname’</i> is not output.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.findfile,</i> <i>g.gisenv</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: g.filename source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
