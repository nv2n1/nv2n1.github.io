---
title: "pfsinyuv(1)"
name: "pfsinyuv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsinyuv/"
description: "pfsinyuv – Read frames from a single .yuv file used by many video codecs"
---

<p>pfsinyuv – Read frames from a single .yuv file used by many video codecs</p> <h2>SYNOPSIS</h2>
<pre><code>pfsinyuv [--verbose] [--quiet] [--width] [--height] [--colorspace] [--noguess] [--chroma-subsampling] [--bit-depth] [--frames] [--help] &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to read an uncompressed yuv file into a pfsstream.</p>
<p>&lt;file&gt; may contain one or more formatting strings, which describe the format of the yuv file. The formatting strings are:</p>
<dl> 
<dt><b>%s</b></dt> 
<dd>The entire description in the format &lt;width&gt;x&lt;height&gt;_&lt;fps&gt;&lt;bitdepth&gt;_&lt;colorspace&gt;_&lt;chroma-format&gt;, for example 1920x1080_25_10b_pq2020_420</dd> 
<dt><b>%d</b></dt> 
<dd>Width in pixels</dd> 
<dt><b>%d</b></dt> 
<dd>Height in pixels</dd> 
<dt><b>%d</b></dt> 
<dd>Bit-depth in bits</dd> 
<dt><b>%s</b></dt> 
<dd>Colorspace, such as 'bt709'</dd> 
<dt><b>%s</b></dt> 
<dd>Chroma subsampling format, either '444' or '420'</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--width, -w</b></dt> 
<dd>Specify the width in pixels of the YUV file</dd> 
<dt><b>--height, -h</b></dt> 
<dd>Specify the height in pixels of the YUV file</dd> 
<dt><b>--fps, -f</b></dt> 
<dd>Specify the frames per second of the YUV file</dd> 
<dt><b>--bit-depth, -b</b></dt> 
<dd>Bit-depth of the integer values stored in the yuv file. A single color component is stored as a byte if bit-depth is 8, or as two bytes otherwise. Default: 10 [bits]</dd> 
<dt><b>--chroma-format, -s</b></dt> 
<dd>Specify the chroma format of the YUV file. Can be one of:</dd>
<dd><i>444</i> Standard 4:4:4 YCbCr format, with no chroma downsampling</dd> 
 
<dd><i>420</i> 4:2:0 YCbCr format, with both colour channels downsampled by half</dd> 
 
<dd><i>V210</i> The v210 format is a packed YUV 4:2:2 (UYVY) format with 10 bits per component</dd></dl>
<p><b>--colorspace, -c</b> Currently it can be either:</p>
<dl> 
 
<dd><i>pq2020</i> for HDR images with BT.2020 colorspace and PQ transfer function, or</dd> 
 
<dd><i>bt709</i> for LDR images in BT.709 (rec.709) colorspace without any transfer function or</dd> 
 
<dd><i>hlg2020</i> for HDR images with BT.2020 colorspace and HLG transfer function.</dd>
</dl>
<p>If no option is specified, colorspace is inferred from the LUMINANNCE tag in the pfsstream: pq2020 if LUMINANCE is ABSOLUTE or RELATIVE, bt709 if LUMINANCE is DISPLAY.</p>
<dl> 
<dt><b>--no-guess, -n</b></dt> 
<dd>Don't try to extract image metadata from the filename</dd> 
<dt><b>--frames, -r</b></dt> 
<dd>Read only frames within the range specified as first:last, or first:step:last. The frames are indexed from 1, so that the to read the first and second frame one needs to specify 1:2.</dd> 
<dt><b>--verbose, -v</b></dt> 
<dd>Print extra information to stderr.</dd> 
<dt><b>--quiet, -q</b></dt> 
<dd>Disable warning message about the change in handling absolute values in RGBE files. See IMPORTANT NOTE below.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinyuv video_1920x1080_10b_25fps_pq2020_444.yuv --frames 100:-1:0 -v | pfsview</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1)</p>
  <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
