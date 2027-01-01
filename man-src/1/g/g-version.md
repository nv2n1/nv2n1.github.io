---
title: "g.version(1)"
name: "g-version"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-version/"
description: "g.version – Displays GRASS version info. Optionally also prints build or copyright information."
---

<p><i></i><b>g.version</b> - Displays GRASS version info. <br/> Optionally also prints build or copyright information.</p> <h2>KEYWORDS</h2>
<p>general, support, citing, copyright, version, license</p> <h2>SYNOPSIS</h2>
<p>g.version g.version --help g.version [-cxbreg] [format=name] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Print also the copyright message</dd> 
<dt><b>-x</b></dt> 
<dd>Print also the citation options</dd> 
<dt><b>-b</b></dt> 
<dd>Print also the build information</dd> 
<dt><b>-r</b></dt> 
<dd>Print also the GIS library revision number and date</dd> 
<dt><b>-e</b></dt> 
<dd>Print also extended info for additional libraries <br/> GDAL/OGR, PROJ, GEOS</dd> 
<dt><b>-g</b></dt> 
<dd>Print info in shell script style (including Git reference commit) [deprecated] <br/> This flag is deprecated and will be removed in a future release. Use format=shell instead.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>format</b>=<i>name</i></dt> 
<dd>Output format <br/> Options: <i>plain, shell, json</i> <br/> Default: <i>plain</i> <br/> <b>plain</b>: Human readable text output <br/> <b>shell</b>: shell script style text output <br/> <b>json</b>: JSON (JavaScript Object Notation)</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.version</i> prints to standard output the GRASS version number, date, the GRASS copyright (<b>-c</b> flag), and GRASS build information (<b>-b</b> flag).</p> <h2>NOTES</h2>
<p>This program requires no command line arguments; the user simply types <i>g.version</i> on the command line to see the version number and date of the GRASS software currently being run by the user.</p>
<p>Information about GRASS core GIS Library can be printed by <b>-r</b> flag.</p>
<p>Version numbers of additional libraries like PROJ, GDAL/OGR or GEOS are printed by <b>-e</b> flag.</p>
<p>See also function version() from Python Scripting Library. <br/>
</p>
<pre>import grass.script as gcore
print gcore.version()
</pre> <h2>EXAMPLES</h2> <h3>Basic info</h3>
<pre>g.version
GRASS 8.4.0 (2024)
</pre> <h3>GIS Library info</h3>
<pre>g.version -r
GRASS 8.4.0 (2024)
libgis revision: c9e8576cf
libgis date: 2024-04-27T09:38:49+00:00
</pre> <h3>Full info in shell script style</h3>
<pre>g.version -rge
version=8.4.0
date=2024
revision=d57f40906
build_date=2024-05-23
build_platform=x86_64-pc-linux-gnu
build_off_t_size=8
libgis_revision=c9e8576cf
libgis_date=2024-04-27T09:38:49+00:00
proj=8.2.1
gdal=3.4.3
geos=3.9.2
sqlite=3.36.0
</pre>
<p>Note: if revision=exported is reported instead of the git hash then the git program was not available during compilation of GRASS and the source code did not contain the .git/ subdirectory (requires e.g. to git clone the GRASS software repository.)</p> <h2>Citing GRASS</h2>
<p>The GRASS Development Team has invested significant time and effort in creating GRASS, please cite it when using it for data analysis. The GRASS Web site offers citations in different styles.</p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Extended info by Martin Landa, Czech Technical University in Prague, Czech Republic</p> <h2>SOURCE CODE</h2>
<p>Available at: g.version source code (history)</p>
<p>Latest change: Monday Dec 08 21:47:55 2025 in commit: d3c6479bef77a58e3b5d85259303dbfb9c1babe8</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
