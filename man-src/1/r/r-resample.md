---
title: "r.resample(1)"
name: "r-resample"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-resample/"
description: "r.resample – GRASS raster map layer data resampling capability."
---

<p><i></i><b>r.resample</b> - GRASS raster map layer data resampling capability.</p> <h2>KEYWORDS</h2>
<p>raster, resample, nearest neighbor</p> <h2>SYNOPSIS</h2>
<p>r.resample r.resample --help r.resample input=string output=string [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>input</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of an input layer</dd> 
<dt><b>output</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of an output layer</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.resample</i> resamples the data values in a user-specified raster input map layer <i>name</i> (bounded by the current geographic region and masked by the current mask), and produces a new raster output map layer <i>name</i> containing the results of the resampling. The category values in the new raster output map layer will be the same as those in the original, except that the resolution and extent of the new raster output map layer will match those of the current geographic region settings (see <i>g.region</i>). <i>r.resample</i> is intended for resampling of discrete raster data (such as land cover, geology or soil type) to a different resolution. Continuous data (such as elevation or temperature) usually require reinterpolation when changing resolution, see <i>r.resamp.interp</i>.</p> <h2>NOTES</h2>
<p>The method by which resampling is conducted is &quot;nearest neighbor&quot; (see <i>r.neighbors</i>). The resulting raster map layer will have the same resolution as the resolution of the current geographic region (set using <i>g.region</i>).</p>
<p>The resulting raster map layer may be identical to the original raster map layer. The <i>r.resample</i> program will copy the color table and history file associated with the original raster map layer for the resulting raster map layer and will create a modified category file which contains description of only those categories which appear in resampled file.</p>
<p>When the user resamples a GRASS <i>reclass</i> file, a true raster map is created by <i>r.resample</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.region,</i> <i>r.mapcalc,</i> <i>r.mfilter,</i> <i>r.neighbors,</i> <i>r.rescale,</i> <i>r.resamp.interp</i> <i></i></p>
<p>Overview: Interpolation and Resampling in GRASS</p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.resample source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
