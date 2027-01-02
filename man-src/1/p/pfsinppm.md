---
title: "pfsinppm(1)"
name: "pfsinppm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsinppm/"
description: "pfsinppm – Load images or frames in PBM formats"
---

<p>pfsinppm – Load images or frames in PBM formats</p> <h2>SYNOPSIS</h2>
<pre><code>pfsinppm (&lt;file&gt; [--linear] [--absolute &lt;max_lum&gt;] [--frames &lt;range&gt;] [--skip-missing]) [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><i>pfsinppm</i> command loads images in PBM formats (PPM, PNM or PGM) and writes <i>pfs</i> stream to the standard output. The <i>pfs</i> stream is usually piped to another program for further processing. To detect the format automatically based on the extension, use <i>pfsin</i> command. For more information on PBM formats, refer to the NetPBM web page (http://netpbm.sourceforge.net/).</p>
<p>Note that PPM or PNM images are low dynamic range. Therefore pixel values (0-255) are scaled to 0-1 before storing them in pfs stream. Similarly, before writing low dynamic range image from pfs stream, pixel values are multiplied by 255. By default, the 'LUMINANCE' tag is set to 'DISPLAY'. The '--linear' switch can force the inverse sRGB transformation and provide linear data. In this case the 'LUMINANCE' tag is set to 'RELATIVE'. '--absolute' switch can be used to convert pixels to absolute luminance values.</p>
<p>To read images from standard input use a single dash '-' instead of filename. The images are read until EOF is reached.</p>
<p>Each file can contain a %d pattern, which is substituted with frame numbers. The pattern has the same syntax as C <i>printf</i> command. For example, you can use %04d to make the frame number four digit with proceedings zeros. See the OPTIONS section below for details.</p> <h2>OPTIONS</h2>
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
<dt>pfsinppm frame%04d.ppm --frames 0:10 | pfsview</dt> 
<dd> <p>Read frames from files frame0000.ppm, frame0001.ppm, ..., frame0010.ppm and show them using pfsview.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1), <b>pfsout</b>(1)</p>
