---
title: "r.support(1)"
name: "r-support"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-support/"
description: "r.support – Allows creation and/or modification of raster map layer support files."
---

<p><i></i><b>r.support</b> - Allows creation and/or modification of raster map layer support files.</p> <h2>KEYWORDS</h2>
<p>raster, metadata</p> <h2>SYNOPSIS</h2>
<p>r.support r.support --help r.support [-bsnd] map=name [title=phrase] [history=phrase] [units=string] [vdatum=string] [source1=phrase] [source2=phrase] [description=phrase] [raster=string] [loadhistory=name] [savehistory=name] [semantic_label=phrase] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-b</b></dt> 
<dd>Delete the semantic label</dd> 
<dt><b>-s</b></dt> 
<dd>Update statistics (histogram, range)</dd> 
<dt><b>-n</b></dt> 
<dd>Create/reset the null file</dd> 
<dt><b>-d</b></dt> 
<dd>Delete the null file</dd> 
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
<dt><b>map</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of raster map</dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Title for resultant raster map</dd> 
<dt><b>history</b>=<i>phrase</i></dt> 
<dd>Text to append to the next line of the map’s metadata file</dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Text to use for map data units</dd> 
<dt><b>vdatum</b>=<i>string</i></dt> 
<dd>Text to use for map vertical datum</dd> 
<dt><b>source1</b>=<i>phrase</i></dt> 
<dd>Text to use for data source, line 1</dd> 
<dt><b>source2</b>=<i>phrase</i></dt> 
<dd>Text to use for data source, line 2</dd> 
<dt><b>description</b>=<i>phrase</i></dt> 
<dd>Text to use for data description or keyword(s)</dd> 
<dt><b>raster</b>=<i>string</i></dt> 
<dd>Raster map from which to copy category table</dd> 
<dt><b>loadhistory</b>=<i>name</i></dt> 
<dd>Text file from which to load history</dd> 
<dt><b>savehistory</b>=<i>name</i></dt> 
<dd>Text file in which to save history</dd> 
<dt><b>semantic_label</b>=<i>phrase</i></dt> 
<dd>Semantic label e.g. S2_8A</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>r.support</b> allows the user to create and/or edit raster map support information. Editing of raster map color tables, category labels, header, history, semantic label elements and title is supported. Category labels can also be copied from another raster map.</p> <h3>Raster semantic labels and band management</h3>
<p>Raster semantic label concept is similar to dimension name in other GIS and remote sensing applications. Most common usage will be assigning a remote sensing platform sensor band identifier to the raster map metadata, although any identifier is supported (see i.band.library). Raster semantic label is suggested to work with imagery classification tools.</p> <h2>EXAMPLES</h2>
<p>These examples are based on the North Carolina dataset, more specifically the <i>landuse</i> raster map. Copy the landuse map to the current mapset <br/>
</p>
<pre>g.copy raster=landuse,my_landuse
</pre> <h3>Update statistics</h3>
<pre>r.support -s map=my_landuse
</pre> <h3>Update Title</h3>
<pre>r.support map=my_landuse title=&quot;Landuse copied&quot;
</pre> <h3>Append to History Metadata</h3>
<pre>r.support map=my_landuse history=&quot;Copied from PERMANENT mapset&quot;
</pre> <h3>Update Units Display</h3>
<pre>r.support map=my_landuse units=meter
</pre> <h3>Set semantic label</h3>
<p>Note: landuse map doesn’t confirm to CORINE specification. This is an example only. <br/>
</p>
<pre>r.support map=my_landuse semantic_label=CORINE_LULC
</pre> <h2>NOTES</h2>
<p>If metadata options such as <b>title</b> or <b>history</b> are given the module will run non-interactively. If only the map name is given <i>r.support</i> will run interactively within a terminal shell and the user with be prompted for input.</p>
<p>Freeform metadata information is stored in a &quot;hist&quot; file which may be appended to by using the <b>history</b> option. Currently this is limited to 50 lines of text with a maximum line length of 78 characters. Any input larger than this will be wrapped to the next line. All other metadata strings available as standard options are limited to 79 characters.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.band.library,</i> <i>r.category,</i> <i>r.describe,</i> <i>r.info,</i> <i>r.null,</i> <i>r.region,</i> <i>r.report,</i> <i>r.semantic.label,</i> <i>r.timestamp</i> <i></i></p> <h2>AUTHORS</h2>
<p>Micharl Shapiro, CERL: Original author <br/> Brad Douglas: GRASS 6 Port <br/> M. Hamish Bowman: command line enhancements <br/> Markus Neteler: category copy from other map <br/> Maris Nartiss: semantic label management</p> <h2>SOURCE CODE</h2>
<p>Available at: r.support source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
