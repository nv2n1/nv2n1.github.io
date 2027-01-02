---
title: "fiign(1)"
name: "fiign"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fiign/"
description: "fiign – low-level manipulation of masks associated to FITS images"
---

<p>fiign – low-level manipulation of masks associated to FITS images</p> <h2>SYNOPSIS</h2>
<pre><code>fiign [options and operations] [&lt;input&gt;] [-o|--output &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>In the context of FITS image data processing, &quot;masks&quot; are per pixel associated meta-data, representing the state of the given pixel. In general, pixels considered to be somehow &quot;bad&quot; are marked with these masks in order to exclude or use only with caution during further processing. These masks can either mark the initial state of the given pixels (e.g. pixels can be marked as hot or bad pixels, which describes the detector itself and not the individual scientific or calibration frames), or masks can be added during the subsequent steps of the processing (e.g. saturated pixels, &quot;outer&quot; pixels). The purpose of the `fiign` program is to give a low-level access to these masks. Although the operations on the images automatically yields the respective operations on the masks (e.g. if an image is transformed or trimmed, the associated mask will also be transformed or trimmed with the same geometry), with this program the masks can be manipulated arbitrarily.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>-i</b>, <b>--input</b> &lt;image file&gt;</dt> 
<dd>Name of the input FITS image file.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;image file&gt;</dt> 
<dd>Name of the output FITS image file (can be the same as the input image file).</dd>
</dl> <h3>Generic pixel masking options:</h3>
<dl> 
<dt><b>-n</b>, <b>--ignore-nonpositive</b></dt> 
<dd>Mask pixels with non-positive values.</dd> 
<dt><b>-g</b>, <b>--ignore-negative</b></dt> 
<dd>Mask pixels with negative values.</dd> 
<dt><b>-z</b>, <b>--ignore-zero</b></dt> 
<dd>Mask pixels with a value of zero.</dd> 
<dt><b>--ignore-mask</b></dt> 
<dd>Completely ignore mask associated to the input image.</dd> 
<dt><b>-M</b>, <b>--input-mask</b> &lt;image file&gt;</dt> 
<dd>Input mask file to co-add to output image mask.</dd> 
<dt><b>-a</b>, <b>--apply-mask</b></dt> 
<dd>Apply the mask to the image, i.e. set the pixel values with non-null mask to be zero (by default, or any other value specified by &quot;-m|--mask-value&quot;).</dd> 
<dt><b>-m</b>, <b>--mask-value</b> &lt;value&gt;</dt> 
<dd>Override the default pixel value (zero) during explicit marking of masked pixels (see also &quot;-a|--apply-mask&quot;).</dd>
</dl> <h3>Marking saturated pixels:</h3>
<dl> 
<dt><b>-s</b> &lt;saturation-level&gt;</dt> 
<dd>Saturation level.</dd> 
<dt><b>-S</b> &lt;image file&gt;</dt> 
<dd>Image containing saturation level on a per pixel basis.</dd> 
<dt><b>--leak-left-right</b>, <b>--leak-lower-upper</b>, <b>--leak-any</b></dt> 
<dd>Readout direction, i.e. orientation of &quot;blooming&quot; stripes.</dd>
</dl> <h3>Mask conversion and expansion:</h3>
<dl> 
<dt><b>--convert</b> &lt;match&gt;:&lt;value&gt;:&lt;reset&gt;:&lt;set&gt;</dt> 
<dd>Convert masks: from a mask which matches to the &lt;match&gt;:&lt;value&gt; pair, i.e. the masks with the type of &lt;match&gt; have a value of &lt;value&gt; the masks specified by &lt;reset&gt; are cleared and the masks specified by &lt;set&gt; are set. The &lt;match&gt;, &lt;value&gt;, &lt;reset&gt; and &lt;set&gt; tags are comma-separated list of mask names (see below).</dd> 
<dt><b>-x</b>, <b>--expand</b> &lt;size&gt;</dt> 
<dd>Expands the mask with the specified size. Applied after all of the previous steps were performed.</dd>
</dl> <h3>Additional mask layers:</h3>
<dl> 
<dt><b>-q</b>, <b>--mask-block</b> block:&lt;mask&gt;:&lt;x1&gt;,&lt;y1&gt;:&lt;x2&gt;,&lt;y2&gt;</dt> 
<dd>Add a rectangular masked area with the specified mask &lt;mask&gt; and with the specified coordinates (&lt;x1&gt;,&lt;y1&gt;: lower-left corner, &lt;x2&gt;,&lt;y2&gt;: upper-right corner, inclusive).</dd> 
<dt><b>-q</b>, <b>--mask-block</b> circle:&lt;mask&gt;:&lt;xc&gt;,&lt;yc&gt;:&lt;radius&gt;</dt> 
<dd>Add a circular masked area with the specified mask &lt;mask&gt; and with the specified cenroid coordinates &lt;xc&gt;,&lt;yc&gt; and radius &lt;radius&gt;.</dd> 
<dt><b>-q</b>, <b>--mask-block</b> pixel:&lt;mask&gt;:&lt;x&gt;,&lt;y&gt;</dt> 
<dd>Add a masked pixel with the specified mask &lt;mask&gt; to the specified coordinates &lt;x&gt;,&lt;y&gt;.</dd> 
<dt><b>-q</b>, <b>--mask-block</b> line:&lt;mask&gt;:&lt;x1&gt;,&lt;y1&gt;:&lt;x2&gt;,&lt;y2&gt;</dt> 
<dd>Add a masked line with the specified mask &lt;mask&gt; connecting the points &lt;x1&gt;,&lt;y1&gt; and &lt;x2&gt;,&lt;y2&gt;.</dd>
</dl> <h3>Mask names:</h3>
<dl> 
<dt>none</dt> 
<dd>no mask at all</dd> 
<dt>clear</dt> 
<dd>same as &quot;none&quot;</dd> 
<dt>fault</dt> 
<dd>mask for faulty pixels</dd> 
<dt>hot</dt> 
<dd>mask for hot pixels</dd> 
<dt>cosmic</dt> 
<dd>mask for marking cosmic pixels</dd> 
<dt>outer</dt> 
<dd>pixels originating from out of image areas</dd> 
<dt>oversaturated</dt> 
<dd>oversaturated pixels</dd> 
<dt>bloomed</dt> 
<dd>&quot;bloomed&quot; pixels (i.e. not oversaturated but neighbouring pixel(s) may be so)</dd> 
<dt>saturated</dt> 
<dd>oversaturated or bloomed pixels</dd> 
<dt>interpolated</dt> 
<dd>pixels having an interpolated value (e.g. hot or cosmic pixels are replaced by the average value of the surrounding pixels).</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
