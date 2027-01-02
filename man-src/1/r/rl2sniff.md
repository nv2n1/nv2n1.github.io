---
title: "rl2sniff(1)"
name: "rl2sniff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rl2sniff/"
description: "rl2sniff – Sniffer tool for RasterLite2"
---

<p>rl2sniff – Sniffer tool for RasterLite2</p> <h2>SYNOPSIS</h2>
<pre><code>rl2sniff
[ARGLIST]</code></pre><h2>DESCRIPTION</h2>
<p><b>rl2sniff</b> is a sniffer tool for RasterLite2. Sometimes handling a relevant number of raster images (may be of different origin and presenting different technical characteristics) isn't an easy task, most notably when your images are dispersed into many different folders. The <b>rl2sniff</b> CLI tool is exactly intended to offer a significant help in organizing and planning any preliminary activity required in order to create and populate your RasterLite2's Coverages.</p>
<p><b>rl2sniff</b> will examine files containing a raster image, and will then create a report showing the more relevant characteristics for each one; the supported arguments are the followings:</p>
<dl> 
<dt>•</dt> 
<dd>arguments specifying the intended target:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>-src</b> <i>pathname</i>: will examine just a single input raster image.</dd> 
<dt>•</dt> 
<dd><b>-dir</b> <i>pathname</i>: will explore a whole directory aka folder.</dd> 
<dt>•</dt> 
<dd>Please note: <b>-src</b> and <b>-dir</b> are mutually exclusive options.</dd> 
<dt>•</dt> 
<dd><b>-ext</b> <i>extension</i>: combined with <b>-dir</b> will restrict the search to a specific raster format.</dd> 
<dt>•</dt> 
<dd>if no target is explicitly selected (e.g. when there are no arguments at all) then the <i>current working directory</i> will be intended by default.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>-wf</b>: any georeferencing information will be always retrieved from a companion worldfile ⟨http://en.wikipedia.org/wiki/World_file⟩ . <p>Please note: in this case any georeferencing found in the <i>worldfile</i> will always override any other information eventually found e.g. within a GeoTIFF image.</p> </dd> 
<dt>•</dt> 
<dd><b>-md5</b>: the output report will include an MD5 checksum ⟨http://en.wikipedia.org/wiki/MD5⟩ computed for each raster file. <p>Please note: computing the MD5 checksums could require a substantial amount of time, most notably when many hundredth huge-sized files are to be scanned.</p> </dd>
</dl>
<p><b>the output report</b>. The report created by <b>rl2sniff</b> simply corresponds to a TXT/TAB being printed on the stdout file. The report's columns are as follows:</p>
<dl> 
<dt>•</dt> 
<dd>columns always supported for both georeferenced and non-georeferenced rasters:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>image_format: e.g. GeoTIFF, TIFF+TFW or ASCII Grid.</dd> 
<dt>•</dt> 
<dd>MD5_checksum: may be NULL is the corresponding option wasn't activated.</dd> 
<dt>•</dt> 
<dd>image_path: the absolute path leading to the raster file.</dd> 
<dt>•</dt> 
<dd>width and height: horizontal and vertical dimensions (in pixels).</dd> 
<dt>•</dt> 
<dd>sample_type, pixel_type and bands: e.g. UINT8, RGB, 3.</dd> 
<dt>•</dt> 
<dd>no_data: value corresponding to NO-DATA pixels (currently supported only for ASCII Grids).</dd> 
<dt>•</dt> 
<dd>compression: e.g. DEFLATE or FAX4; NONE if uncompressed.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>columns supported only for raster of the georeferenced type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>srid: the declared SRID value; -1 if unknown / unspecified.</dd> 
<dt>•</dt> 
<dd>x_resolution and y_resolution: horizontal and vertical pixel resolution.</dd> 
<dt>•</dt> 
<dd>min_x, min_y, max_x and max_y: extreme points of the raster's bounding box aka BBOX.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print usage information</dd> 
<dt><b>-src</b> <i>pathname</i>, <b>--src-path</b> <i>pathname</i></dt> 
<dd>single Image/Raster path</dd> 
<dt><b>-dir</b> <i>pathname</i>, <b>--dir-path</b> <i>pathname</i></dt> 
<dd>directory path</dd> 
<dt><b>-ext</b> <i>extension</i>, <b>--file-ext</b> <i>extension</i></dt> 
<dd>file extension (e.g. .tif)</dd> 
<dt><b>-wf</b>, <b>--worldfile</b></dt> 
<dd>requires a Worldfile</dd> 
<dt><b>-md5</b>, <b>--md5-checksum</b></dt> 
<dd>enabling MD5 checksums</dd>
</dl>
