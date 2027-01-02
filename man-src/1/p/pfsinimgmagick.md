---
title: "pfsinimgmagick(1)"
name: "pfsinimgmagick"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsinimgmagick/"
description: "pfsinimgmagick – Load images or frames using ImageMagick++ library"
---

<p>pfsinimgmagick – Load images or frames using ImageMagick++ library</p> <h2>SYNOPSIS</h2>
<pre><code>pfsinimgmagick (&lt;file&gt; [--linear] [--absolute &lt;max_lum&gt;] [--frames &lt;range&gt;] [--skip-missing]) [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command can load images or frames in the multitude of image formats supported by the ImageMagick library. This includes but is not limited to: BMP, JPG, PNG, GIF, EPS, TIFF, DPX. See the manual page of ImageMagick for the full list of available formats.</p>
<p><b>pfsinimgmagick</b> reads images or frames from files and writes <i>pfs</i> stream to the Standard Output. The <i>pfs</i> stream is usually piped to another program for further processing. To detect the format automatically based on the extension, use <i>pfsin</i> command.</p>
<p>The output of <b>pfsinimgmagick</b> is scaled to 0-1 range, unless '--absolute' option is specified. By default, the 'LUMINANCE' tag is set to 'DISPLAY' contents. Using the '--linear' switch you can force the inverse sRGB transformation to provide linear data. In this case the 'LUMINANCE' tag is set to 'RELATIVE' contents. '--absolute' switch can be used to convert pixels to absolute luminance values.</p>
<p>This command handles properly 'alpha' channel (transparency) stored in images.</p>
<p>Each file can contain a %d pattern, which is substituted with frame numbers. The pattern has the same syntax as C <i>printf</i> command. For example, you can use %04d to make the frame number four digit with proceedings zeros. You can select the frames using the following options (the options must be always given after the file name):</p>

<dl> 
<dt><b>--frames &lt;range&gt;</b></dt> 
<dd>Range is given in mathlab / octave format: <p><b>startframe:step:endframe</b></p> <p>Frame numbers start with <b>startframe</b> (default 0), are increased by <b>step</b> (default 1) and stop at <b>endframe</b> You can skip one of those values, for example <i>1:100</i> for frames 1,2,...,100 and <i>0:2:</i> for frame 0,2,4,... up to the last file that exists.</p>  </dd> 
<dt><b>--skip-missing</b></dt> 
<dd>Skip up to ten frames in a row if corresponding files are missing. Otherwise the program stops reading sequence at the first file that does not exists. This switch does not apply to the first frame in a sequence. This switch can be useful if there is a rendered animation where some of the frame has not been generated.  </dd> 
<dt><b>--linear, -l</b></dt> 
<dd>Converts pixel values to linear luminance (XYZ), assuming the sRGB color space for the input image. The maximum pixel value (255,255,255) is mapped to Y=1. <i>LUMINANCE</i> tag is set to RELATIVE.  </dd> 
<dt><b>--absolute &lt;max_lum&gt;, -a &lt;max_lum&gt;</b></dt> 
<dd><b>--absolute</b> converts pixel values to an absolute linear luminance (XYZ), that is the color space, in which channel Y contains luminance given in cd/m^2. The sRGB color space is assumed for the input image. The maximum pixel value (255,255,255) is mapped to Y=<i>&lt;max_lum&gt;</i>. <i>&lt;max_lum&gt;</i> is typically set to 80 [cd/m^2] for a CRT monitor. <i>LUMINANCE</i> tag is set to ABSOLUTE. <b>--absolute</b> process images almost the same as <b>--relative</b>, but additionally it scales all pixels by <i>&lt;max_lum&gt;</i>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinimgmagick frame%04d.dpx --frames 0:10 | pfsview</dt> 
<dd> <p>Read frames from files frame0000.dpx, frame0001.dpx, ..., frame0010.dpx and show them using pfsview.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>pfsinimgmagick can not read frames from the Standard Input.</p>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1), <b>pfsout</b>(1) <b><a href="/docs/linux/man/1-imagemagick/">ImageMagick</a></b>(1)</p>
