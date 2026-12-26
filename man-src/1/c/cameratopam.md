---

title: "cameratopam(1)"
name: "cameratopam"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cameratopam/"
description: "cameratopam – convert raw camera image to PAM"
---

<p>cameratopam – convert raw camera image to PAM</p>
 <h2>SYNOPSIS</h2>
<p>cameratopam</p><p>[input_file_name]</p><p>[-identify_only] [-quick_interpolate] [-half_size] [-four_color_rgb] [-document_mode] [-balance_auto] [-balance_camera] [-red_scale=float] [-blue_scale=float] [-brightness=fraction] [-no_clip_color] [-rgb] [-secondary] [-linear] [-verbose]</p><p>All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one to designate an option. You may use either white space or an equals sign between an option name and its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>cameratopam</b> converts from any of dozens of raw camera image formats to PAM.</p>
<p>Digital still cameras often can produce images in a special raw format in addition to something more standard such as TIFF or JFIF (JPEG). Software supplied with the camera allows you to manipulate the image using information which is lost when the camera converts to the common format. A particular camera model often has a unique raw format.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>cameratopam</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-identify_only</b></dt> 
<dd>Report to Standard Error the format of the input image but don't generate an output image. Program fails if it cannot recognize the format.  </dd> 
<dt><b>-verbose</b></dt> 
<dd>Report to Standard Error details of the processing.  </dd> 
<dt><b>-quick_interpolate</b></dt> 
<dd>Use simple bilinear interpolation for quick results. The default is to use a slow, high-quality adaptive algorithm.  </dd> 
<dt><b>-half_size</b></dt> 
<dd>Half-size the output image. Instead of interpolating, reduce each 2x2 block of sensors to one pixel. Much faster than <b>-quick_interpolate</b>.  </dd> 
<dt><b>-four_color_rgb</b></dt> 
<dd>Interpolate RGB as four colors. This causes a slight loss of detail, so use this only if you see false 2x2 mesh patterns in blue sky.  </dd> 
<dt><b>-document_mode</b></dt> 
<dd>Show the raw data as a grayscale image with no interpolation. This is good for photographing black and white documents.  </dd> 
<dt><b>-balance_auto</b></dt> 
<dd>Automatic color balance. The default is to use a fixed color balance based on a white card photographed in sunlight.  </dd> 
<dt><b>-balance_camera</b></dt> 
<dd>Use the color balance specified by the camera. If <b>cameratopam</b> can't find this, it prints a warning and reverts to the default.  </dd> 
<dt><b>-red_scale=</b><i>float</i></dt> 
 
<dt><b>-blue_scale</b><i>float</i></dt> 
<dd>Further adjust the color balance by multiplying the red and blue channels by these values. Both default to 1.0.  </dd> 
<dt><b>-brightness=</b><i>float</i></dt> 
<dd>Change the output brightness. Default is 1.0.  </dd> 
<dt><b>-no_clip_color</b></dt> 
<dd>By default, <b>cameratoapm</b> clips all colors to prevent pink hues in the highlights. Combine this option with <b>-brightness=0.25</b> to leave the image data completely unclipped.  </dd> 
<dt><b>-rgb</b></dt> 
<dd>Write raw camera colors to the output file. By default, <b>cameratoapm</b> converts to sRGB colorspace.  </dd> 
<dt><b>-secondary</b></dt> 
<dd>For cameras based on the Fuji Super CCD SR, this option causes <b>cameratopam</b> to use the secondary sensors, in effect underexposing the image by four stops to reveal detail in the highlights. <b>cameratopam</b> silently ignores this option for all other cameras.  </dd> 
<dt><b>-linear</b></dt> 
<dd>This option causes <b>cameratopam</b> to generate a variation on PAM that has &quot;linear&quot; color samples. In true PAM, each sample in the image raster is gamma-corrected; i.e. it is essentially proportional to brightness. With the <b>linear</b> option, <b>cameratopam</b> generates an image in which the samples are instead proportional to light intensity. <p>Without <b>-linear</b>, the image maxval is 255, so the image contains one byte per sample. With <b>-linear</b>, the maxval is 65535, so the image contains two bytes per sample.</p> <p>Without <b>-linear</b>, <b>cameratopam</b> uses a 99th percentile white point. With <b>-linear</b>, it doesn't. I don't know what that means.</p>     </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>411toppm</b>(1), <b><a href="/docs/linux/man/1-pamflip/">pamflip</a></b>(1), <b>pam</b>(1),</p>
 <h2>HISTORY</h2>
<p><b>cameratopam</b> was new in Netpbm 10.28 (June 2005).</p>
<p>It was derived from the program <a href="https://dechifro.org/dcraw/"><b>dcraw</b> by Dave Coffin</a> , by Bryan Henderson in April 2005. Bryan replaced the part that generates the Netpbm output image and removed the Adobe Photoshop output function. Bryan changed the command syntax and made other small changes to make the program consistent with Netpbm. He also split the source code into manageable pieces (<b>dcraw</b> had a single 5000 line source file).</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/cameratopam.html</b></dd>
</dl>
