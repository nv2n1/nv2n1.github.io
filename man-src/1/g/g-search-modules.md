---
title: "g.search.modules(1)"
name: "g-search-modules"
section: "1"
letter: "g"
url: "/docs/linux/man/1-g-search-modules/"
description: "g.search.modules – Search in GRASS modules using keywords"
---

<p><i></i><b>g.search.modules</b> - Search in GRASS modules using keywords</p> <h2>KEYWORDS</h2>
<p>general, modules, search</p> <h2>SYNOPSIS</h2>
<p>g.search.modules g.search.modules --help g.search.modules [-anmkcgj] [keyword=string[,string,...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-a</b></dt> 
<dd>Display only modules where all keywords are available (AND), default: OR</dd> 
<dt><b>-n</b></dt> 
<dd>Invert selection (logical NOT)</dd> 
<dt><b>-m</b></dt> 
<dd>Search in manual pages too (can be slow)</dd> 
<dt><b>-k</b></dt> 
<dd>Search only for the exact keyword in module keyword list <br/> Instead of full text search, search only in actual keywords</dd> 
<dt><b>-c</b></dt> 
<dd>Use colorized (more readable) output to terminal</dd> 
<dt><b>-g</b></dt> 
<dd>Shell script format</dd> 
<dt><b>-j</b></dt> 
<dd>JSON format</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>keyword</b>=<i>string[,</i><i>string</i>,...]</dt> 
<dd>Keyword to be searched <br/> List all modules if not given</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>g.search.module</i> searches for given keyword in GRASS modules name, description, keywords and optionally manpages, too. Also installed addons are considered in the search.</p> <h2>NOTES</h2>
<p>Multiple keywords may be specified, <i>g.search.modules</i> will search for all of them.</p> <h2>EXAMPLES</h2>
<p>Search all modules, where keywords <i>buffer</i> OR <i>clip</i> can be found: <br/>
</p>
<pre>g.search.modules keyword=buffer,clip
r.circle
    keywords: raster,buffer,geometry,circle
    description: Creates a raster map containing concentric rings around a
                 given point.
r.buffer.lowmem
    keywords: raster,buffer
    description: Creates a raster map showing buffer zones surrounding cells
                 that contain non-NULL category values. This is the low-
                 memory alternative to the classic r.buffer module.
r.buffer
    keywords: raster,buffer
    description: Creates a raster map showing buffer zones surrounding cells
                 that contain non-NULL category values.
</pre>
<p>Search all modules, where keywords <i>overlay</i> AND <i>clip</i> can be found with some fancy terminal output (not shown here): <br/>
</p>
<pre>g.search.modules keyword=clip,overlay -a -c
v.clip
    keywords: vector,clip,area
    description: Extracts features of input map which overlay features
                 of clip map.
v.overlay
    keywords: vector,geometry,spatial
              query,clip,difference,intersection,union
    description: Overlays two vector maps offering clip, intersection,
                 difference, symmetrical difference, union operators.
</pre>
<p>Search in manual pages as well: <br/>
</p>
<pre>g.search.modules -m keyword=kapri
db.execute
    keywords: database,attribute table,SQL
    description: Executes any SQL statement. For SELECT statements use
                 ’db.select’.
db.select
    keywords: database,attribute table,SQL
    description: Selects data from attribute table. Performs SQL query
                 statement(s).
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>g.manual</i> <i></i></p> <h2>AUTHORS</h2>
<p>Jachym Cepicky, OpenGeoLabs s.r.o., Czech Republic: original author <br/> Anika Bettge, mundialis, Germany: addon search added</p> <h2>SOURCE CODE</h2>
<p>Available at: g.search.modules source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | General index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
