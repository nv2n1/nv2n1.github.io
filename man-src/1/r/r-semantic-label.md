---
title: "r.semantic.label(1)"
name: "r-semantic-label"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-semantic-label/"
description: "r.semantic.label – Manages semantic label information assigned to a single raster map or to a list of raster maps."
---

<p><i></i><b>r.semantic.label</b> - Manages semantic label information assigned to a single raster map or to a list of raster maps.</p> <h2>KEYWORDS</h2>
<p>general, imagery, semantic label, image collections</p> <h2>SYNOPSIS</h2>
<p>r.semantic.label r.semantic.label --help r.semantic.label map=name[,name,...] [semantic_label=name[,name,...]] operation=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>map</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of raster map(s)</dd> 
<dt><b>semantic_label</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of semantic label identifier (example: S2_1)</dd> 
<dt><b>operation</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Operation to be performed <br/> Options: <i>add, remove, print</i> <br/> Default: <i>add</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.semantic.label</i> allows assigning a semantic label information to a single raster map or to a list of specified raster maps. Semantic label can be defined by <b>semantic_label</b> option. Already assigned semantic label can be removed from a specified raster map by <b>operation=remove</b>. The module also allows printing detailed semantic label information already assigned to a raster map by <b>operation=print</b>.</p>
<p>Either a single raster map or a list of raster maps can be given by <b>map</b> option.</p> <h2>NOTES</h2>
<p>Note that <i>only raster maps from the current mapsets</i> can be modified.</p>
<p>For more information about semantic label concept and supported sensors (generic multispectral system, Landsat-5, Landsat-7, Landsat-8, Sentinel-2) see the <i>i.band.library</i> module.</p>
<p>Semantic labels are supported by temporal GRASS modules. Name of STRDS can be extended by band identifier in order to filter the result by a semantic label. See <i>t.register</i>, <i>t.rast.list</i>, <i>t.info</i> and <i>t.rast.mapcalc</i> modules for examples.</p> <h2>EXAMPLES</h2> <h3>Assign semantic label to a single raster map</h3>
<pre>r.semantic.label map=T33UVR_20180506T100031_B01 semantic_label=S2_1
</pre> <h3>Assign semantic label to a list of raster maps</h3>
<pre>r.semantic.label map=T33UVR_20180506T100031_B01,T33UVR_20180521T100029_B01 semantic_label=S2_1,S2_1
</pre> <h3>Assign different semantic labels to a list of raster maps</h3>
<pre>r.semantic.label map=T33UVR_20180506T100031_B01,T33UVR_20180506T100031_B02 semantic_label=S2_1,S2_2
</pre> <h3>Remove semantic label from a list of raster maps</h3>
<pre>r.semantic.label map=T33UVR_20180506T100031_B01,T33UVR_20180506T100031_B02 operation=remove
</pre> <h3>Print semantic label information about single raster map</h3>
<pre>r.semantic.label map=T33UVR_20180506T100031_B01 operation=print
</pre> <h3>Print extended semantic label information for a list of raster map</h3>
<pre>r.semantic.label map=T33UVR_20180506T100031_B01,T33UVR_20180506T100031_B02 operation=print
</pre> <h2>KNOWN ISSUES</h2>
<p><i>r.semantic.label</i> allows managing semantic labels only related to 2D raster maps.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.band.library,</i> <i>r.info,</i> <i>r.support</i> <i></i></p> <h2>AUTHORS</h2>
<p>Martin Landa <br/> Development sponsored by mundialis GmbH &amp; Co. KG (for the openEO EU H2020 grant 776242)</p> <h2>SOURCE CODE</h2>
<p>Available at: r.semantic.label source code (history)</p>
<p>Latest change: Friday Feb 07 19:16:09 2025 in commit: a82a39f673b97fafcfce1604dc3e6015cb96487a</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
