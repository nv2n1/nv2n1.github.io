---
title: "nib-conform(1)"
name: "nib-conform"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nib-conform/"
description: "nib-conform – Python3 bindings to various neuroimaging data formats"
---

<p>nib-conform – Python3 bindings to various neuroimaging data formats</p> <h2>DESCRIPTION</h2>
<p>usage: nib-conform [-h] [--out-shape OUT_SHAPE OUT_SHAPE OUT_SHAPE]</p>
<dl> 
 
<dd>[--voxel-size VOXEL_SIZE VOXEL_SIZE VOXEL_SIZE] [--orientation ORIENTATION] [-f] [-V] infile outfile</dd>
</dl>
<p>Conform neuroimaging volume to arbitrary shape and voxel size.</p> <h3>positional arguments:</h3>
<dl> 
<dt>infile</dt> 
<dd>Neuroimaging volume to conform.</dd> 
<dt>outfile</dt> 
<dd>Name of output file.</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--out-shape</b> OUT_SHAPE OUT_SHAPE OUT_SHAPE</dt> 
<dd>Shape of the conformed output.</dd> 
<dt><b>--voxel-size</b> VOXEL_SIZE VOXEL_SIZE VOXEL_SIZE</dt> 
<dd>Voxel size in millimeters of the conformed output.</dd> 
<dt><b>--orientation</b> ORIENTATION</dt> 
<dd>Orientation of the conformed output.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Overwrite existing output files.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
