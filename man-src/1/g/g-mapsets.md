---
title: "g.mapsets(1)"
name: "g-mapsets"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-mapsets/"
description: "g.mapsets – Modifies or reports the user’s current mapset search path. Affects the user’s access to data existing under the other mapsets in the current project."
---

<p><i></i><b>g.mapsets</b> - Modifies or reports the user’s current mapset search path. <br/> Affects the user’s access to data existing under the other mapsets in the current project.</p> <h2>KEYWORDS</h2>
<p>general, settings, project, search path</p> <h2>SYNOPSIS</h2>
<p>g.mapsets g.mapsets --help g.mapsets [-lps] mapset=name[,name,...] operation=string format=name [separator=character] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-l</b></dt> 
<dd>List all available mapsets in alphabetical order</dd> 
<dt><b>-p</b></dt> 
<dd>Print mapsets in current search path</dd> 
<dt><b>-s</b></dt> 
<dd>Launch mapset selection GUI dialog</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>mapset</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of mapset (default: current search path) <br/> Name(s) of existing mapset(s) to add/remove or set</dd> 
<dt><b>operation</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Operation to be performed <br/> Options: <i>set, add, remove</i> <br/> Default: <i>add</i></dd> 
<dt><b>format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Output format <br/> Options: <i>plain, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Plain text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd> 
<dt><b>separator</b>=<i>character</i></dt> 
<dd>Field separator <br/> Special characters: pipe, comma, space, tab, newline</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.mapsets</i> modifies/prints the user’s current mapset search path. For basic information about GRASS <i>mapset</i>, <i>project</i> and <i>data base</i> refer to GRASS Quickstart.</p>
<p>A <i>mapset</i> holds a distinct set of data layers, each relevant to the same (or a subset of the same) geographic region, and each drawn in the same map coordinate system. At the outset of every GRASS session, the user identifies a GRASS data base, project (previously called location), and mapset that are to be the user’s <i>current data base</i>, <i>current</i> <i>project</i>, and <i>current mapset</i> for the duration of the session; any maps created by the user during the session will be stored under the <i>current mapset</i> set at the session’s outset (see <i>g.mapset</i> [without an &quot;s&quot;] and <i>g.gisenv</i> for changing the mapset with a session).</p>
<p>The user can add, modify, and delete data layers that exist under their <i>current mapset</i>. Although the user can also <i>access</i> (i.e., use) data that are stored under <i>other</i> mapsets in the same GRASS project using the mapname@mapsetname notation or mapset search path, the user can only make permanent changes (create or modify data) located in the <i>current mapset</i>. The user’s <i>mapset search path</i> lists the order in which other mapsets in the same GRASS project can be searched and their data accessed by the user. The user can modify the listing and order in which these mapsets are accessed by modifying the mapset search path; this can be done using the <i>g.mapsets</i> command. This program allows the user to use other’s relevant map data without altering the original data layer, and without taking up disk space with a copy of the original map. The mapname@mapsetname notation may be used irrespective of the mapset search path, i.e., any map found in another mapset with sufficient <i>g.access</i> privileges may be called in such a manner.</p>
<p><i>g.mapsets</i> shows the user available mapsets under the current GRASS project, lists mapsets to which the user currently has access, and lists the order in which accessible mapsets will be accessed by GRASS programs searching for data files. The user is then given the opportunity to add or delete mapset names from the search path, or modify the order in which mapsets will be accessed.</p>
<p>When the user specifies the name of a data base element file (e.g., a particular vector map, raster map, imagery group file, etc.) to a GRASS program, the program searches for the named file under each of the mapsets listed in the user’s mapset search path in the order listed there until the program finds a file of the given name. Users can also specify a file by its mapset, to make explicit the mapset from which the file is to be drawn; e.g., the command: <br/>
</p>
<pre>g.copy raster=soils@PERMANENT,my_soils
</pre><p>ensures that a new file named my_soils is to be a copy of the file soils from the mapset PERMANENT.</p><p>In each project there is the special mapset <b>PERMANENT</b> included in the mapset search path, as this mapset typically contains base maps relevant to many applications. Often, other mapsets which contain sets of interpreted maps will be likewise included in the user’s mapset search path. Suppose, for example, that the mapset <i>Soil_Maps</i> contains interpreted soils map layers to which the user wants access. The mapset <i>Soil_Maps</i> should then be included in the user’s <i>search path</i> variable.</p>
<p>The <i>mapset search path</i> is saved as part of the current mapset. When the user works with that mapset in subsequent GRASS sessions, the previously saved mapset search path will be used (and will continue to be used until it is modified by the user with <i>g.mapsets</i>).</p> <h2>NOTES</h2>
<p>By default <i>g.mapsets</i> adds to the current <i>mapset search</i> <i>path</i> mapsets named by <b>mapset</b> option. Alternatively mapsets can be removed (<b>operation=remove</b>) from the search path or defined by <b>operation=set</b>.</p>
<p>Users can restrict others’ access to their mapset files through use of <i>g.access</i>. Mapsets to which access is restricted can still be listed in another’s mapset search path; however, access to these mapsets will remain restricted.</p> <h2>EXAMPLES</h2> <h3>Selecting mapsets with the graphical mapset manager</h3>
<p>Using the <b>-s</b> flag, a convenient graphical mapset manager can be opened to select and deselect other mapsets (the actual mapset and the PERMANENT mapset are always selected): <br/>
</p>
<pre>g.mapsets -s
</pre> <h3>Print available mapsets</h3>
<p>All available mapsets in the current project can be printed out by <br/>
</p>
<pre>g.mapsets -l
Available mapsets:
PERMANENT user1 user2
</pre>
<p>Mapsets can be also printed out as json by setting the format option to &quot;json&quot; (<b>format=&quot;json&quot;</b>). <br/>
</p>
<pre>    g.mapsets format=&quot;json&quot; -l
    {
      &quot;mapsets&quot;: [
        &quot;PERMANENT&quot;,
        &quot;user1&quot;,
        &quot;user2&quot;
      ]
    }
</pre> <h3>Add new mapset</h3>
<p>Add mapset ’user2’ to the current mapset search path <br/>
</p>
<pre>g.mapsets mapset=user2 operation=add
</pre>
<p>The current mapset search path is changed accordingly <br/>
</p>
<pre>g.mapsets -p
Accessible mapsets:
user1 user2
</pre> <h3>Overwrite current search path</h3>
<p>Overwrite current search path <br/>
</p>
<pre>g.mapsets mapset=user1,PERMANENT operation=set
</pre> <h3>Using shortcuts for search path</h3>
<p>The current mapset can be defined by a shortcut &quot;.&quot; (dot) <br/>
</p>
<pre>g.mapsets mapset=.,PERMANENT operation=set
</pre>
<p><i>Note:</i> The current mapset will be always included in the search path on the first position even if you change its position or omit the current mapset from the <b>mapset</b> option. <br/>
</p>
<pre>g.mapsets -p
Accessible mapsets:
user1 PERMANENT
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.access,</i> <i>g.copy,</i> <i>g.gisenv,</i> <i>g.list,</i> <i>g.mapset</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory <br/> Greg Koerper, ManTech Environmental Technology, Inc. <br/> Updated to GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: g.mapsets source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
