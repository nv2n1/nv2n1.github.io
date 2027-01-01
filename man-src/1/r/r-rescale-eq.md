---
title: "r.rescale.eq(1)"
name: "r-rescale-eq"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-rescale-eq/"
description: "r.rescale.eq – Rescales histogram equalized the range of category values in a raster map layer."
---

<p><i></i><b>r.rescale.eq</b> - Rescales histogram equalized the range of category values in a raster map layer.</p> <h2>KEYWORDS</h2>
<p>raster, rescale</p> <h2>SYNOPSIS</h2>
<p>r.rescale.eq r.rescale.eq --help r.rescale.eq input=name [from=min,max] output=name to=min,max [title=phrase] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dd>The name of the raster map to be rescaled</dd> 
<dt><b>from</b>=<i>min,max</i></dt> 
<dd>The input data range to be rescaled (default: full range of input map)</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>The resulting raster map name</dd> 
<dt><b>to</b>=<i>min,max</i> <b>[required]</b></dt> 
<dd>The output data range</dd> 
<dt><b>title</b>=<i>phrase</i></dt> 
<dd>Title for new raster map</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <i>r.rescale.eq</i> program rescales the range of category values appearing in a raster map layer with equalized histogram. A new raster map layer, and an appropriate category file and color table based upon the original raster map layer, are generated with category labels that reflect the original category values that produced each category. This command is useful for producing representations with a reduced number of categories from a raster map layer with a large range of category values (e.g., elevation). <i>Rescaled</i> map layers are appropriate for use in such GRASS commands as <i>r.stats</i>, <i>r.report</i>, and <i>r.coin</i>.</p> <h2>EXAMPLE</h2>
<p>To rescale an elevation raster map layer with category values ranging from 1090 meters to 1800 meters into the range 0-255, the following command line could be used (without the <i>from</i> parameter, the full value range will be used): <br/>
</p>
<pre>r.rescale.eq input=elevation from=1090,1800 output=elevation.255 to=0,255
</pre> <h2>NOTES</h2>
<p>Category values that fall beyond the input range will become NULL. This allows the user to select a subset of the full category value range for rescaling if desired. This also means that the user should know the category value range for the input raster map layer. The user can request the <i>r.rescale.eq</i> program to determine this range, or can obtain it using the <i>r.describe</i> or <i>r.info</i> command. If the category value range is determined using <i>r.rescale.eq</i>, the input raster map layer is examined, and the minimum and maximum non-NULL category values are selected as the input range.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>r.coin,</i> <i>r.describe,</i> <i>r.info,</i> <i>r.mapcalc,</i> <i>r.reclass,</i> <i>r.rescale,</i> <i>r.report,</i> <i>r.resample,</i> <i>r.stats</i> <i></i></p> <h2>AUTHOR</h2>
<p>Michael Shapiro, U.S.Army Construction Engineering Research Laboratory</p> <h2>SOURCE CODE</h2>
<p>Available at: r.rescale.eq source code (history)</p>
<p>Latest change: Wednesday May 21 09:11:03 2025 in commit: 45102055f4f205276ad5f85b5775b70c6583a26f</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
