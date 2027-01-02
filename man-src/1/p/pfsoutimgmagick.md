---
title: "pfsoutimgmagick(1)"
name: "pfsoutimgmagick"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsoutimgmagick/"
description: "pfsoutimgmagick – Write images or frames using Image Magick library"
---

<p>pfsoutimgmagick – Write images or frames using Image Magick library</p> <h2>SYNOPSIS</h2>
<pre><code>pfsoutimgmagick [--linear] [--quality &lt;val&gt;] [--bit-depth] [--frames &lt;range&gt;]) &lt;file&gt; [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command can write images or frames in the multitude of image formats supported by the ImageMagick library. This includes but is not limited to: BMP, JPG, PNG, GIF, EPS, TIFF, DPX. See the manual page of ImageMagick for the full list of available formats.</p>
<p><b>pfsoutimgmagick</b> reads images or frames in <i>pfs</i> format from the Standard Input and writes them under the specified file name(s).</p>
<p>The input of <b>pfsinimgmagick</b> must be within 0-1 range. If <i>LUMINANCE</i> tag set is set to <i>RELATIVE</i> or <i>ABSOLUTE</i>, the linear values will be gamma corrected, assuming sRGB color space. Use <i>--linear</i> switch to disable gamma correction.</p>
<p>The images are stored using the bit-depth for which the ImageMagick library was compiled (default is 16 bit). Note that some formats (for example JPEG) do not support encoding more than 8 bits per color channel. To use higher bit-depths, store images in the PNG format.</p>
<p>This command stores 'ALPHA' channel if it is present in the pfs stream.</p>
<p>Each file name can contain a %d pattern, which is substituted with frame numbers. The pattern has the same syntax as C <i>printf</i> command. For example, you can use %04d to make the frame number four digit with proceedings zeros. You can select the frames using the following options (the options must be always given after the file name):</p>
<dl> 
<dt><b>--frames &lt;range&gt;</b></dt> 
<dd>Range is given in mathlab / octave format: <p><b>startframe:step:endframe</b></p> <p>Frame numbers start with <b>startframe</b> (default 0), are increased by <b>step</b> (default 1) and stop at <b>endframe</b> You can skip one of those values, for example <i>1:100</i> for frames 1,2,...,100 and <i>0:2:</i> for frame 0,2,4,... up to the last file that exists.</p> </dd> 
<dt><b>--srgb, -s</b></dt> 
<dd>Apply the sRGB non-linearity (approximately 2.2 gamma) before writing a file. This can be used instead of using <i>pfsgamma -g 2.2</i> to store the result of some tone-mapping operators. The option will compress contrast to make sure that tone values are properly shown on a display. It should be only used with linearized (not gamma corrected) images that are normalized to the 0-1 range.</dd> 
<dt><b>--quality</b> &lt;val&gt;, <b>-q</b> &lt;val&gt;</dt> 
<dd>Set JPEG/PNG compression level from 1 to 100. Default 75.</dd> 
<dt><b>--bit-depth</b> &lt;val&gt;, <b>-b &lt;val&gt;</b></dt> 
<dd>Enforce bit-depth (per color channel). The allowed values are from 8 to 32. If not specified, the bit depth from the pfs stream ('BITDEPTH' tag) will be used instead. If the 'BITDEPTH' tag is missing, the ImageMagick default value will be used (usually 16). The bit depth of actually stored file may be lower of that specified, if the file format does not support higher bit depths.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt> <br/> pfsin test.jpg | pfsout test.png</dt> 
<dd>Convert from one image format to another.</dd> 
<dt> <br/> pfsin --linear test.jpg | pfsout --srgb test.png</dt> 
<dd>The same as above, but apply inverse gamma correction after reading an image (--linear) and then apply gamma correction before writing an image (--srgb).</dd>
</dl> <h2>BUGS</h2>
<p>pfsoutimgmagick can not write frames to the standard output.</p>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p> <h2>SEE ALSO</h2>
<p><b>pfsout</b>(1) <b><a href="/docs/linux/man/1-imagemagick/">ImageMagick</a></b>(1)</p>
