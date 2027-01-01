---
title: "gdal_pansharpen(1)"
name: "gdal_pansharpen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdal_pansharpen/"
description: "gdal_pansharpen – Perform a pansharpen operation."
---

<p>gdal_pansharpen – Perform a pansharpen operation.</p> <h2>SYNOPSIS</h2>
<pre><code>gdal_pansharpen [--help] [--help-general]
                &lt;pan_dataset&gt;
                &lt;spectral_dataset&gt;[,band=&lt;num&gt;] [&lt;spectral_dataset&gt;[,band=&lt;num&gt;]]...
                &lt;out_dataset&gt;
                [-of &lt;format&gt;] [-b &lt;band&gt;]... [-w &lt;weight_val&gt;]...
                [-r {nearest|bilinear|cubic|cubicspline|lanczos|average}]
                [-threads {ALL_CPUS|&lt;number&gt;}] [-bitdepth &lt;val&gt;] [-nodata &lt;val&gt;]
                [-spat_adjust {union|intersection|none|nonewithoutwarning}]
                [-co &lt;NAME&gt;=&lt;VALUE&gt;]... [-q]</code></pre><h2>DESCRIPTION</h2>
<p><b>gdal_pansharpen</b> performs a pan-sharpening operation. It can create a &quot;classic&quot; output dataset (such as GeoTIFF), or a VRT dataset describing the pan-sharpening operation.</p>
<p>More details can be found in the <i>Pansharpened VRT</i> section.</p>
<p><b>NOTE:</b></p> <p>gdal_pansharpen is a Python utility, and is only available if GDAL Python bindings are available.</p><p><b>TIP:</b></p> <p>Equivalent in new &quot;gdal&quot; command line interface:</p><p>See <i>gdal raster pansharpen</i>.</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help message and exit</dd>
</dl><dl> 
<dt><b>--help-general</b></dt> 
<dd>Gives a brief usage message for the generic GDAL commandline options and exit.</dd>
</dl><dl> 
<dt><b>-of &lt;format&gt;</b></dt> 
<dd>Select the output format. If not specified, the format is guessed from the extension. Use the short format name. <b>VRT</b> can also be used.</dd>
</dl><dl> 
<dt><b>-b &lt;band&gt;</b></dt> 
<dd>Select band <i>band</i> from the input spectral bands for output. Bands are numbered from 1 in the order spectral bands are specified. Multiple <b>-b</b> switches may be used. When no -b switch is used, all input spectral bands are set for output.</dd>
</dl><dl> 
<dt><b>-w &lt;weight_val&gt;</b></dt> 
<dd>Specify a weight for the computation of the pseudo panchromatic value. There must be as many -w switches as input spectral bands.</dd>
</dl><dl> 
<dt><b>-r {nearest|bilinear|cubic|cubicspline|lanczos|average}</b></dt> 
<dd>Select a resampling algorithm. <b>cubic</b> is the default.</dd>
</dl><dl> 
<dt><b>-threads {ALL_CPUS|&lt;number&gt;}</b></dt> 
<dd>Specify number of threads to use to do the resampling and pan-sharpening itself. Can be an integer number or <b>ALL_CPUS</b>.</dd>
</dl><dl> 
<dt><b>-bitdepth &lt;val&gt;</b></dt> 
<dd>Specify the bit depth of the panchromatic and spectral bands (e.g. 12). If not specified, the NBITS metadata item from the panchromatic band will be used if it exists.</dd>
</dl><dl> 
<dt><b>-nodata &lt;val&gt;</b></dt> 
<dd>Specify nodata value for bands. Used for the resampling and pan-sharpening computation itself. If not set, deduced from the input bands, provided they have a consistent setting.</dd>
</dl><dl> 
<dt><b>-spat_adjust {union|intersection|none|nonewithoutwarning}</b></dt> 
<dd>Select behavior when bands have not the same extent. See <i>SpatialExtentAdjustment</i> documentation in <i>Pansharpened VRT</i> <b>union</b> is the default.</dd>
</dl><dl> 
<dt><b>-co &lt;NAME&gt;=&lt;VALUE&gt;</b></dt> 
<dd>Many formats have one or more optional creation options that can be used to control particulars about the file created. For instance, the GeoTIFF driver supports creation options to control compression, and whether the file should be tiled. <p>The creation options available vary by format driver, and some simple formats have no creation options at all. A list of options supported for a format can be listed with the <i>--format</i> command line option but the documentation for the format is the definitive source of information on driver creation options. See <i>Raster drivers</i> format specific documentation for legal creation options for each format.</p> </dd>
</dl><dl> 
<dt><b>-q</b></dt> 
<dd>Suppress progress monitor and other non-error output.</dd>
</dl><dl> 
<dt><b>&lt;pan_dataset&gt;</b></dt> 
<dd>Dataset with panchromatic band (first band will be used).</dd>
</dl><dl> 
<dt><b>&lt;spectral_dataset&gt;[,band=&lt;num&gt;]</b></dt> 
<dd>Dataset with one or several spectral bands. If the band option is not specified, all bands of the datasets are taken into account. Otherwise, only the specified (num)th band. The same dataset can be repeated several times.</dd>
</dl><dl> 
<dt><b>&lt;out_dataset&gt;</b></dt> 
<dd>Output dataset</dd>
</dl><p>Bands should be in the same projection.</p> <h2>RETURN STATUS CODE</h2>
<p>The program returns status code 0 in case of success, and non-zero in case of error (non-blocking errors emitted as warnings are considered as a successful execution).</p> <h2>EXAMPLE</h2> <h3>Example 1: With spectral bands in a single dataset</h3> 
<pre>gdal_pansharpen panchro.tif multispectral.tif pansharpened_out.tif
</pre>
<h3>Example 2: With a few spectral bands from a single dataset, reordered</h3> 
<pre>gdal_pansharpen panchro.tif multispectral.tif,band=3 multispectral.tif,band=2 multispectral.tif,band=1 pansharpened_out.tif
</pre>
<h3>Example 3: With spectral bands in several datasets</h3> 
<pre>gdal_pansharpen panchro.tif band1.tif band2.tif band3.tif pansharpened_out.tif
</pre>
<h3>Example 4: Specifying weights</h3> 
<pre>gdal_pansharpen -w 0.7 -w 0.2 -w 0.1 panchro.tif multispectral.tif pansharpened_out.tif
</pre>
<h3>Example 5: Specify RGB bands from a RGBNir multispectral dataset while computing the pseudo panchromatic intensity on the 4 RGBNir bands</h3> 
<pre>gdal_pansharpen -b 1 -b 2 -b 3 panchro.tif rgbnir.tif pansharpened_out.tif
</pre>
<h2>AUTHOR</h2>
<p>Even Rouault &lt;even.rouault@spatialys.com&gt;</p> <h2>COPYRIGHT</h2>
<p>1998-2026</p>
