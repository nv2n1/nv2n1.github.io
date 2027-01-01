---
title: "i.ortho.elev(1)"
name: "i-ortho-elev"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ortho-elev/"
description: "i.ortho.elev – Select or modify the target elevation model."
---

<p><i></i><b>i.ortho.elev</b> - Select or modify the target elevation model.</p> <h2>KEYWORDS</h2>
<p>imagery, orthorectify</p> <h2>SYNOPSIS</h2>
<p>i.ortho.elev i.ortho.elev --help i.ortho.elev [-p] group=name [project=name] [mapset=name] [elevation=name] [math_expression=string] [units=string] [null_value=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-p</b></dt> 
<dd>Print currently selected elevation map and exit</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>group</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of imagery group for ortho-rectification</dd> 
<dt><b>project</b>=<i>name</i></dt> 
<dd>Project (location) name <br/> Name of the target project (location)</dd> 
<dt><b>mapset</b>=<i>name</i></dt> 
<dd>Name of mapset (default: current search path) <br/> Name of the target mapset</dd> 
<dt><b>elevation</b>=<i>name</i></dt> 
<dd>Name of elevation map to use for ortho-rectification</dd> 
<dt><b>math_expression</b>=<i>string</i></dt> 
<dd>Math expression to convert to real elevation</dd> 
<dt><b>units</b>=<i>string</i></dt> 
<dd>Unit of the elevation map <br/> Options: <i>miles, feet, meters, kilometers, acres, hectares</i></dd> 
<dt><b>null_value</b>=<i>string</i></dt> 
<dd>No data value</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.ortho.elev</i> is used to select or modify the target elevation model for orthorectification of imagery. This elevation model is essential for both the computation of photo-to-target parameters and for the actual orthorectification of imagery group files. The elevation model selected should cover the entire area of the image group to be orthorectified. Optionally, scaled elevation data can be converted to real elevation values specifying a mathematical expression.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.ortho.photo</i> <br/> i.ortho.camera <br/> g.gui.photo2image <br/> g.gui.image2target <br/> i.ortho.init <br/> i.rectify </p> <h2>AUTHORS</h2>
<p>Mike Baba, DBA Systems, Inc. <br/> Bugfixes and enhancements for GRASS GIS 7 by Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: i.ortho.elev source code (history)</p>
<p>Latest change: Monday Jun 09 20:45:43 2025 in commit: e2e9b358ee8fc51a2cd5fd8c20ea084537b6e29e</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
