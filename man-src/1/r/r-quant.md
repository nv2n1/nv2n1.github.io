---
title: "r.quant(1)"
name: "r-quant"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-quant/"
description: "r.quant – Produces the quantization file for a floating-point map."
---

<p><i></i><b>r.quant</b> - Produces the quantization file for a floating-point map.</p> <h2>KEYWORDS</h2>
<p>raster, statistics, quantization</p> <h2>SYNOPSIS</h2>
<p>r.quant r.quant --help r.quant [-tr] input=string[,string,...] [rules=name] [basemap=string] [fprange=dmin,dmax] [range=min,max] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-t</b></dt> 
<dd>Truncate floating point data</dd> 
<dt><b>-r</b></dt> 
<dd>Round floating point data</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>string[,</i><i>string</i>,...] <b>[required]</b></dt> 
<dd>Raster map(s) to be quantized</dd> 
<dt><b>rules</b>=<i>name</i></dt> 
<dd>Path to rules file (&quot;-&quot; to read from stdin)</dd> 
<dt><b>basemap</b>=<i>string</i></dt> 
<dd>Base map to take quant rules from</dd> 
<dt><b>fprange</b>=<i>dmin,dmax</i></dt> 
<dd>Floating point range: dmin,dmax</dd> 
<dt><b>range</b>=<i>min,max</i></dt> 
<dd>Integer range: min,max</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.quant</i> produces the quantization file for a floating-point map.</p>
<p>The <i>map</i> parameter defines the map for which the rules are to be created. If more than one map is specified, then this implies that the floating-point range is the minimum and maximum of all the maps together, unless either <i>basemap=map</i> or <i>fprange=min,max</i> is specified.</p> <h3>Quant rules</h3>
<p>The quant rules have to be entered interactively.</p>
<p>If rules is specified, the input has the form:</p>

<pre>value1:value2:cat1:[cat2]
</pre>
<p>where <i>value1</i> and <i>value2</i> are floating point values and <i>cat1</i> and <i>cat2</i> are integers. If <i>cat2</i> is missing, it is taken to be equal to <i>cat1</i>. All values can be <i>&quot;*&quot;</i> which means infinity.</p> <h2>NOTE</h2>
<p>It is an error to specify both <i>basemap</i> and <i>fprange</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.support,</i> <i>r.null</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, Olga Waupotitsch, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.quant source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
