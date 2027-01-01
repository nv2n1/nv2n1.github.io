---
title: "r.in.png(1)"
name: "r-in-png"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-in-png/"
description: "r.in.png – Imports non-georeferenced PNG format image."
---

<p><i></i><b>r.in.png</b> - Imports non-georeferenced PNG format image.</p> <h2>KEYWORDS</h2>
<p>raster, import, PNG</p> <h2>SYNOPSIS</h2>
<p>r.in.png r.in.png --help r.in.png [-fh] input=name output=name [title=string] [gamma=float] [alpha=float] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Create floating-point map (0.0 - 1.0)</dd> 
<dt><b>-h</b></dt> 
<dd>Output image file header only and exit</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input file</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>title</b>=<i>string</i></dt> 
<dd>Title for created raster map</dd> 
<dt><b>gamma</b>=<i>float</i></dt> 
<dd>Display gamma</dd> 
<dt><b>alpha</b>=<i>float</i></dt> 
<dd>Alpha threshold</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.in.png</i> imports a non-georeferenced Portable Network Graphics (PNG) image as a GRASS raster map. Georeferencing .wld files are not supported, for that <i>r.import</i> can be used.</p> <h2>NOTES</h2>
<p>In order to assign georeferencing after import use <i>r.region</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.import,</i> <i>r.in.gdal,</i> <i>r.out.png,</i> <i>r.region</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro <br/> Alex Shevlakov <br/> Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.in.png source code (history)</p>
<p>Latest change: Thursday May 08 20:58:05 2025 in commit: 4144ba81fa125e1549fc52e1cf5feb4fa004be8b</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
