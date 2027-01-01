---
title: "g.download.location(1)"
name: "g-download-location"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-download-location/"
description: "g.download.location – Download GRASS project (location) from the web Get GRASS project from an URL or file path"
---

<p><i></i><b>g.download.location</b> - Download GRASS project (location) from the web <br/> Get GRASS project from an URL or file path</p> <h2>KEYWORDS</h2>
<p>general, data, download, import</p> <h2>SYNOPSIS</h2>
<p>g.download.location g.download.location --help g.download.location url=string [name=name] [path=path] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<p><i>g.download.location</i> has been renamed to g.download.project and exists for backwards compatibility reasons. It will be removed in the next major version.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.download.project</i> <i></i></p> <h2>AUTHOR</h2>
<p>Vaclav Petras, NCSU GeoForAll Lab</p> <h2>SOURCE CODE</h2>
<p>Available at: g.download.location source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
