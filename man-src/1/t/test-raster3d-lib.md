---
title: "test.raster3d.lib(1)"
name: "test-raster3d-lib"
section: "1"
letter: "t"
url: "/docs/linux/man/1-test-raster3d-lib/"
description: "test.raster3d.lib – Performs unit and integration tests for the raster3d library"
---

<p><i></i><b>test.raster3d.lib</b> - Performs unit and integration tests for the raster3d library</p> <h2>KEYWORDS</h2>
<p>raster3d, unit test</p> <h2>SYNOPSIS</h2>
<p>test.raster3d.lib test.raster3d.lib --help test.raster3d.lib [-ul] [unit=string] [depths=integer] [rows=integer] [cols=integer] [tile_size=integer] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-u</b></dt> 
<dd>Run all unit tests</dd> 
<dt><b>-l</b></dt> 
<dd>Switch zip compression on</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>unit</b>=<i>string</i></dt> 
<dd>Choose the unit tests to run <br/> Options: <i>coord, putget, large</i></dd> 
<dt><b>depths</b>=<i>integer</i></dt> 
<dd>The number of depths to be used for the large file put/get value test <br/> Default: <i>20</i></dd> 
<dt><b>rows</b>=<i>integer</i></dt> 
<dd>The number of rows to be used for the large file put/get value test <br/> Default: <i>5400</i></dd> 
<dt><b>cols</b>=<i>integer</i></dt> 
<dd>The number of columns to be used for the large file put/get value test <br/> Default: <i>10800</i></dd> 
<dt><b>tile_size</b>=<i>integer</i></dt> 
<dd>The tile size in kilo bytes to be used for the large file put/get value test. Set the tile size to 2048 and the number of row*cols*depths &gt; 130000 to reproduce the tile rle error. <br/> Default: <i>32</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>test.raster3d.lib</i> is a module dedicated for testing the raster 3d library functionality and to perform benchmark runs. This module is used by the testing framework to perform library tests.</p> <h2>AUTHOR</h2>
<p>Sören Gebbert</p> <h2>SOURCE CODE</h2>
<p>Available at: test.raster3d.lib source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:53:39 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
