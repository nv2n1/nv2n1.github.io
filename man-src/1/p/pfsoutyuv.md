---
title: "pfsoutyuv(1)"
name: "pfsoutyuv"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsoutyuv/"
description: "pfsoutyuv – Write frames to .yuv file used by many video codecs"
---

<p>pfsoutyuv – Write frames to .yuv file used by many video codecs</p> <h2>SYNOPSIS</h2>
<pre><code>pfsoutyuv [--verbose] [--quiet] [--bitdepth] [--colorspace] [--downsample-filter] [--chroma-format] &lt;file&gt; [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to write the pfsstream to an uncompressed .yuv file.</p>
<p>If the output color space is LDR (bt709), the input pfs stream should be in the gamma corrected sRGB color space. If the output color space is HDR (pq2020 or hgl2020), the input pfs stream should be in linear RGB color space.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--bitdepth, -b</b></dt> 
<dd>bit-depth of the integer values stored in the yuv file. a single color component is stored as a byte if bit-depth is 8, or as two bytes otherwise. default: 10 [bits]</dd> 
<dt><b>--colorspace, -c</b></dt> 
<dd>Currently it can be either:</dd>
<dd><i>pq2020</i> for HDR images with BT.2020 colorspace and PQ transfer function, or</dd> 
 
<dd><i>hlg2020</i> for HDR images with BT.2020 colorspace and HLG transfer function, or</dd> 
 
<dd><i>bt709</i> for LDR images in BT.709 (rec.709) colorspace without any transfer function.</dd></dl>
<p>If no option is specified, colorspace is inferred from the LUMINANCE tag in the pfsstream: pq2020 if LUMINANCE is ABSOLUTE or RELATIVE, bt709 if LUMINANCE is DISPLAY.</p>
<dl> 
<dt><b>--chroma-format, -f</b></dt> 
<dd>The sampling format for the chroma channels. Can be one of:</dd>
<dd><i>444</i> The standard 4:4:4 format with no chroma downsampling.</dd> 
 
<dd><i>420</i> The 4:2:0 format with both colour channels being downsampled by half.</dd> 
 
<dd>default: 420</dd></dl>
<dl> 
<dt><b>--downsample-filter, -f</b></dt> 
<dd>The filter weights used when downsampling to 4:2:0. Can be either</dd>
<dd><i>f0</i> Weighting = [1/8, 3/4, 1/8]</dd> 
 
<dd><i>f1</i> Weighting = [1/4, 1/2, 1/4]</dd> 
 
<dd>default: f0</dd></dl>
<dl> 
<dt><b>--srgb-input -s</b></dt> 
<dd>Set if the input is gamma corrected, though this will be inferred otherwise from the LUMINANCE tag in the pfs stream</dd> 
<dt><b>--linear-input -l</b></dt> 
<dd>As above, set if the input contains linear luminance values</dd> 
<dt><b>--verbose, -v</b></dt> 
<dd>Print extra information to stderr.</dd> 
<dt><b>--quiet, -q</b></dt> 
<dd>Disable warning message about the change in handling absolute values in RGBE files. See IMPORTANT NOTE below.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt> <br/> pfsin frame%04d.exr | pfsoutyuv video%s.yuv</dt> 
<dd>Converts a sequence of frames frame0000.exr, frame0001.exr, ... to a yuv file.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1)</p>
  <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
