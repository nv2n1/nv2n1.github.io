---
title: "g.download.project(1)"
name: "g-download-project"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-download-project/"
description: "g.download.project – Download GRASS project from the web Get GRASS project from an URL or file path"
---

<p><i></i><b>g.download.project</b> - Download GRASS project from the web <br/> Get GRASS project from an URL or file path</p> <h2>KEYWORDS</h2>
<p>general, data, download, import</p> <h2>SYNOPSIS</h2>
<p>g.download.project g.download.project --help g.download.project url=string [name=name] [path=path] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>url</b>=<i>string</i> <b>[required]</b></dt> 
<dd>URL of the archive with a project to be downloaded <br/> URL of ZIP, TAR.GZ, or other similar archive</dd> 
<dt><b>name</b>=<i>name</i></dt> 
<dd>Project (location) name <br/> Project name (not path to project)</dd> 
<dt><b>path</b>=<i>path</i></dt> 
<dd>GRASS database directory <br/> Default: path to the current GRASS database</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.download.project</i> downloads an archived (e.g., .zip or .tar.gz) project (previously called location) from a given URL and unpacks it to a specified or current GRASS Spatial Database. URL can be also a local file on the disk. If the archive contains a directory which contains a project, the module will recognize that and use the project automatically. The first directory which is a project is used. Other projects or any other files are ignored.</p> <h2>EXAMPLES</h2> <h3>Download the full GRASS sample project within a running session</h3>
<p>Download and unpack the full North Carolina sample project into the user’s HOME directory: <br/>
</p>
<pre>g.download.project url=https://grass.osgeo.org/sampledata/north_carolina/nc_spm_full_v2beta1.tar.gz path=$HOME
</pre> <h3>Download the full GRASS sample project in a temporary session</h3>
<p>In a temporary session, download and unpack the full North Carolina sample project into the user’s HOME directory: <br/>
</p>
<pre>grass --tmp-project XY --exec g.download.project url=https://grass.osgeo.org/sampledata/north_carolina/nc_spm_full_v2beta1.tar.gz path=$HOME
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.mapset,</i> <i>g.mapsets,</i> <i>r.proj,</i> <i>v.proj,</i> <i>g.proj.all</i> <i></i></p> <h2>AUTHOR</h2>
<p>Vaclav Petras, NCSU GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: g.download.project source code (history)</p>
<p>Latest change: Wednesday Nov 12 08:25:04 2025 in commit: 631d74bc6dbc09177e9c50eaf5debf9b107f7401</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
