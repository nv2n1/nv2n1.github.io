---
title: "i.spectral(1)"
name: "i-spectral"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-spectral/"
description: "i.spectral – Displays spectral response at user specified locations in group or images."
---

<p><i></i><b>i.spectral</b> - Displays spectral response at user specified locations in group or images.</p> <h2>KEYWORDS</h2>
<p>imagery, querying, raster, multispectral</p> <h2>SYNOPSIS</h2>
<p>i.spectral i.spectral --help i.spectral [-cgt] [group=name] [subgroup=name] [raster=name[,name,...]] coordinates=east,north[,east,north,...] [output=name] [format=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Show sampling coordinates instead of numbering in the legend (valid for -g flag)</dd> 
<dt><b>-g</b></dt> 
<dd>Use gnuplot for display</dd> 
<dt><b>-t</b></dt> 
<dd>output to text file</dd> 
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
<dt><b>group</b>=<i>name</i></dt> 
<dd>Name of input imagery group</dd> 
<dt><b>subgroup</b>=<i>name</i></dt> 
<dd>Name of input imagery subgroup</dd> 
<dt><b>raster</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>coordinates</b>=<i>east,north[,</i><i>east,north</i>,...] <b>[required]</b></dt> 
<dd>Coordinates</dd> 
<dt><b>output</b>=<i>name</i></dt> 
<dd>Name for output image is valid for -g (or text file for -t flag)</dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Graphics format for output file (valid for -g flag) <br/> Options: <i>png, eps, svg</i> <br/> Default: <i>png</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.spectral</i> displays spectral response at user specified locations in images.</p> <h2>NOTES</h2>
<p>This script requires the launch of one of the supported monitors (cairo, png, ps) or gnuplot to be installed.</p> <h2>EXAMPLE</h2>
<p>Analysis of LANDSAT TM7 channels (North Carolina dataset): <br/>
</p>
<pre>g.region raster=lsat7_2002_10 -p
i.spectral -g raster=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50,lsat7_2002_70 \
           coordinates=636069,215440,637958,223393,633277,223605
</pre><p>Spectral plot of 3 different land cover types: (1) water, (2) green vegetation, and (3) highway</p>
<p>North Carolina sample dataset: <br/>
</p>
<pre>g.region raster=lsat7_2002_10 -p
LIST=`g.list type=raster pattern=&quot;lsat7_2002_[1-5,7]0&quot; separator=&quot;,&quot;`
d.mon start=cairo output=plot.png
i.spectral raster=$LIST coordinates=637502.25,221744.25
d.mon stop=cairo
</pre><p>This will search all LANDSAT map for 2002 but select only the B, G, R, NIR, and MIR channels.</p><h2>SEE ALSO</h2>
<p><i></i> <i>d.where,</i> <i>r.what,</i> <i>Cairo driver,</i> <i>PNG driver,</i> <i>PS driver (Postscript)</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Neteler <br/> Francesco Pirotti</p> <h2>SOURCE CODE</h2>
<p>Available at: i.spectral source code (history)</p>
<p>Latest change: Friday Mar 07 23:20:43 2025 in commit: b94776ae711b613e98849395a1b4635336af9479</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
