---
title: "geotifcp(1)"
name: "geotifcp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geotifcp/"
description: "geotifcp – Copy TIFF with updated GeoTIFF Metadata"
---

<p>geotifcp – Copy TIFF with updated GeoTIFF Metadata</p>
 <h2>SYNOPSIS</h2>
<pre><code>geotifcp [options] [-e esri_worldfile] [-g metadata] input output</code></pre><h2>DESCRIPTION</h2>
<p><b>geotifcp</b> is identical in function to the LIBTIFF program <b>tiffcp</b>, with the additional feature that if the &quot;<b>-g</b>&quot; option is used the GeoTIFF information from the file will be installed into the output file. The &quot;<b>-e</b> <i>worldfile</i>&quot; option will override the tiepoint and scale information from the metadata file based on the contents of the ESRI worldfile.</p>
<p>If the &quot;<b>-g</b>&quot; option is not used the geotiff information from the source file is preserved in the new output file.</p>
<p>&quot;<b>geotifcp</b>&quot; inherits all the other file-transformation capabilities of the <b>tiffcp</b> program; for help on the additional parameters give the command:</p>

<pre>% geotifcp -h
</pre>
<p>The metadata format is the same as is described in the <b>listgeo</b>(1) program. Normally metadata files for use with <b>geotifcp</b> are generated from a similar file with <b>listgeo</b>, and then modified by hand as required.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b> <i>file</i></dt> 
<dd>install GeoTIFF metadata from <i>file</i></dd> 
<dt><b>-4</b> <i>proj4_str</i></dt> 
<dd>install GeoTIFF metadata from proj4 string</dd> 
<dt><b>-e</b> <i>file</i></dt> 
<dd>install positioning info from ESRI Worldfile <i>file</i></dd> 
<dt><b>-a</b></dt> 
<dd>append to output instead of overwriting</dd> 
<dt><b>-8</b></dt> 
<dd>write BigTIFF instead of default ClassicTIFF</dd> 
<dt><b>-o</b> <i>offset</i></dt> 
<dd>set initial directory offset</dd> 
<dt><b>-p</b> contig</dt> 
<dd>pack samples contiguously (e.g. RGBRGB...)</dd> 
<dt><b>-p</b> separate</dt> 
<dd>store samples separately (e.g. RRR...GGG...BBB...)</dd> 
<dt><b>-s</b></dt> 
<dd>write output in strips</dd> 
<dt><b>-t</b></dt> 
<dd>write output in tiles</dd> 
<dt><b>-i</b></dt> 
<dd>ignore read errors</dd> 
<dt><b>-d</b></dt> 
<dd>truncate 8 bitspersample to 4bitspersample</dd> 
<dt><b>-r</b> <i>#</i></dt> 
<dd>make each strip have no more than <i>#</i> rows</dd> 
<dt><b>-w</b> <i>#</i></dt> 
<dd>set output tile width (pixels)</dd> 
<dt><b>-l</b> <i>#</i></dt> 
<dd>set output tile length (pixels)</dd> 
<dt><b>-f</b> lsb2msb</dt> 
<dd>force lsb-to-msb FillOrder for output</dd> 
<dt><b>-f</b> msb2lsb</dt> 
<dd>force msb-to-lsb FillOrder for output</dd> 
<dt><b>-c</b> lzw[:opts]</dt> 
<dd>compress output with Lempel-Ziv &amp; Welch encoding</dd> 
<dt><b>-c</b> zip[:opts]</dt> 
<dd>compress output with deflate encoding</dd> 
<dt><b>-c</b> jpeg[:opts]</dt> 
<dd>compress output with JPEG encoding</dd> 
<dt><b>-c</b> packbits</dt> 
<dd>compress output with packbits encoding</dd> 
<dt><b>-c</b> g3[:opts]</dt> 
<dd>compress output with CCITT Group 3 encoding</dd> 
<dt><b>-c</b> g4</dt> 
<dd>compress output with CCITT Group 4 encoding</dd> 
<dt><b>-c</b> none</dt> 
<dd>use no compression algorithm on output</dd>
</dl>
<p>Group 3 options:</p>
<dl> 
<dt><b>1d</b></dt> 
<dd>use default CCITT Group 3 1D-encoding</dd> 
<dt><b>2d</b></dt> 
<dd>use optional CCITT Group 3 2D-encoding</dd> 
<dt><b>fill</b></dt> 
<dd>byte-align EOL codes</dd>
</dl>
<p>For example, <b>-c</b> g3:2d:fill to get G3-2D-encoded data with byte-aligned EOLs</p>
<p>JPEG options:</p>
<dl> 
<dt><b>#</b></dt> 
<dd>set compression quality level (0-100, default 75)</dd> 
<dt><b>r</b></dt> 
<dd>output color image as RGB rather than YCbCr</dd>
</dl>
<p>For example, <b>-c</b> jpeg:r:50 to get JPEG-encoded RGB data with 50% comp. quality</p>
<p>LZW and deflate options:</p>
<dl> 
<dt><b>#</b></dt> 
<dd>set predictor value</dd>
</dl>
<p>For example, <b>-c</b> lzw:2 to get LZW-encoded data with horizontal differencing</p>
 <h2>SEE ALSO</h2>
<p><b>applygeo</b>(1) <b>listgeo</b>(1)</p>
