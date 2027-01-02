---
title: "pfstmo_mantiuk08(1)"
name: "pfstmo_mantiuk08"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_mantiuk08/"
description: "pfstmo_mantiuk08 – Display adaptive tone mapping"
---

<p>pfstmo_mantiuk08 – Display adaptive tone mapping</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_mantiuk08 [--display-function &lt;df-spec&gt;] [--display-size=&lt;size-spec&gt;] [--color-saturation &lt;float&gt;] [--contrast-enhancement &lt;float&gt;] [--white-y=&lt;float&gt;] [--fps=&lt;frames-per-second&gt;] [--output-tone-curve=&lt;file name&gt;] [--verbose] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This command applies the display adaptive tone mapping, which attempts to preserve contrast of an input (HDR) image as close as possible given the characteristic of an output display. Use this tone mapping operator if you want to preserve original image appearance, or slightly enhance contrast (-<b>e</b> option) while maintaining the natural look of images. The operator can also compensate for ambient light reflections on a screen, and for varying dynamic range and brightness of a display. The operator is suitable for video sequences as it prevents high-frequency changes in tone-curve between consecutive frames, which would result in flickering. Note that the temporal filtering is always active and there is no need to specify an argument to switch it on.</p>
<p>More details can be found in:</p>
<dl> 
 
<dd>Rafal Mantiuk, Scott Daly and Louis Kerofsky.</dd> 
 
<dd>Display Adaptive Tone Mapping.</dd> 
 
<dd>In: ACM Transactions on Graphics 27 (3), 2008.</dd> 
 
<dd>http://www.mpi-inf.mpg.de/resources/hdr/datmo/</dd>
</dl>
<p>If you find this TMO useful in your research project, please cite the paper above.</p>
<p>This operator also employs color correction mechanism from:</p>
<dl> 
 
<dd>Radoslaw Mantiuk, Rafal Mantiuk, Anna Tomaszewska, Wolfgang Heidrich.</dd> 
 
<dd>Color Correction for Tone Mapping.</dd> 
 
<dd>In: Computer Graphics Forum (Proc. of EUROGRAPHICS'09), 28(2), 2009.</dd> 
 
<dd>http://zgk.wi.ps.pl/color_correction/</dd>
</dl>
<p>The result of this TMO does not require gamma correction.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--display-function</b> &lt;<i>df-spec</i>&gt;, <b>-d</b> &lt;<i>df-spec</i>&gt;</dt> 
<dd>To adapt tone-mapping to different displays, this operator must be provided a display function. The display function describes how output luminance of a display changes with pixel values. If no parameter is given, the command assumes <b>-df pd=lcd</b> (see <i>Pre-defined</i> <i>display</i> below). There are several ways to specify the display function:</dd> 
<dt><i>Gamma-gain-black-ambient display model</i></dt> 

<dd>g=&lt;float&gt;:l=&lt;float&gt;:b=&lt;float&gt;:k=&lt;float&gt;:a=&lt;float&gt;[:n=&lt;float&gt;]</dd> 
 
<dd>Gamma-gain-black-ambient model can approximate a range of displays and is a compact way to specify a display function. It assumes that a display function has the following form:</dd> 
 
<dd>L_d(I) = (l-b)*I^gamma + b + k/pi*a</dd> 
 
<dd>The parameters are as follows:</dd></dl> <dl> 
<dt><b>g</b> -</dt> 
<dd>gamma or exponent of a display function (default 2.2, usually from 1.8 to 2.8)</dd> 
<dt><b>l</b> -</dt> 
<dd>peak luminance of a display in cd/m^2 (default 100, from 80 for CRTs to 500 or more for newer displays)</dd> 
<dt><b>b</b> -</dt> 
<dd>black level, which is luminance of a black pixel when the display is on (default 1, usually from 0.3 to 1 cd/m^2)</dd> 
<dt><b>k</b> -</dt> 
<dd>reflectivity of a screen (assuming that it is diffuse) (default 0.01, usually about 0.01 (1%) for LCD displays, more for CRTs)</dd> 
<dt><b>a</b> -</dt> 
<dd>ambient illumination in lux. Typical values are:</dd>
</dl> <dl> 
<dt>50 lux</dt> 
<dd>Family living room (dim, <b>default</b>)</dd> 
<dt>400 lux</dt> 
<dd>A brightly lit office</dd> 
<dt>32000 lux</dt> 
<dd>Sunlight on an average day (min.)</dd> 
<dt>100000 lux</dt> 
<dd>Sunlight on an average day (max.)</dd>
</dl> <dl> 
<dt><i>Pre-defined display</i></dt> 

<dd><b>pd</b>=<i>&lt;display_type&gt;</i><i></i></dd> 
 
<dd>Use pre-defined display type. This options are for convenience only and they do not mean to accurately model the response of a particular display. The following <i>display type</i>s are recognized:</dd></dl> <dl> 
<dt><b>lcd_office</b> (g=2.2, l=100, b=0.8, k=0.01, a=400 )</dt> 
<dd>lcd set to &quot;office&quot; mode seen in bright environment</dd> 
<dt><b>lcd</b> (g=2.2, l=200, b=0.8, k=0.01, a=60 )</dt> 
<dd>typical lcd seen in dim environment (<b>default</b>)</dd> 
<dt><b>lcd_bright</b> (g=2.6, l=500, b=0.5, k=0.01, a=10 )</dt> 
<dd>newer LCD TV seen in dark environment</dd> 
<dt><b>crt</b> (g=2.2, l=80, b=1, k=0.02, a=60 )</dt> 
<dd>CRT monitor seen in dim environment</dd>
<dd>The parameters in the parenthesis are the same as for the gamma-gain-black-ambient model explained above.</dd></dl>
<dl> 
<dt><i>Lookup-table</i></dt> 

<dd><b>lut</b>=<i>&lt;file&gt;</i><i></i></dd> 
 
<dd>This is the most accurate specification of the display response function, but requires measuring it with a luminance meter. The lookup table should account also for ambient light, so that it is recommended to use the luminance meter that can measure screen luminance from a distance, such as Minolta LS-100 (as opposed to those that use rubber tube touching a display that eliminates the influence of ambient light). The &lt;file&gt; must be a comma-separated text file in a format (CSV) with two columns: first column represents pixel values (from 0.0 to 1.0) and the second physical luminance in cd/m^2. Both the pixel value and the luminance should increase in each raw.</dd></dl>
<dl> 
<dt><b>--display-size</b>=&lt;<i>size-spec</i>&gt;, <b>-s</b>=&lt;<i>size_spec</i>&gt;</dt> 
<dd>Specifies how large the image appears to a viewer and what is the viewing distance. If no parameter is given, <b>-s ppd=30</b> is assumed. Since this tone-mapper is global, display size has moderate effect on the resulting images and thus skipping this parameter should not do much harm. There are two ways to specify image size:</dd>
</dl> <dl> 
<dt><b>vres</b>=&lt;lines&gt;:<b>vd</b>=&lt;screen_heights&gt;[:<b>d</b>=&lt;<i>meters</i>&gt;]</dt> 

</dl> <dl> 
<dt><b>vres</b></dt> 
<dd>- screen's vertical resolution in lines, for example 1024.</dd> 
<dt><b>vd</b></dt> 
<dd>- viewing distance specified as multiplies of screen height. For example if the display is seen from 0.5m and the height of its screen is 25cm, <b>vd</b>=2.</dd> 
<dt><b>d</b></dt> 
<dd>- (optional) viewing distance in meters. This is to account for lower eye's sensitivity for larger viewing distances (although the effect is negligible). By default <b>-d</b>=0.5 is assumed.</dd>
</dl> <dl> 
<dt><b>ppd</b>=&lt;<i>pixels_per_visual_degree</i>&gt;[:<b>d</b>=&lt;<i>meters</i>&gt;]</dt> 

</dl> <dl> 
<dt><b>ppd</b></dt> 
<dd>- how many pixels spans one visual degree.</dd> 
<dt><b>d</b></dt> 
<dd>- (optional) viewing distance in meters. This is to account for lower eye's sensitivity for larger viewing distances (although the effect is negligible). By default <b>-d</b>=0.5 is assumed.</dd>
</dl> <dl> 
<dt><b>--color-saturation</b> &lt;<i>float</i>&gt;, <b>-c</b> &lt;<i>float</i>&gt;</dt> 
<dd>Decrease or increase color saturation after tone mapping. Default value <b>-c=1</b> attempts to preserve color appearance of the original image. Use values &gt;1 to increase and &lt;1 to decrease color saturation.</dd> 
<dt><b>--contrast-enhancement</b> &lt;<i>float</i>&gt;, <b>-e</b> &lt;<i>float</i>&gt;</dt> 
<dd>By default this tone-mapper attempts to preserve contrast of an input image (<b>-e=1</b>). This parameter controls whether the contrast of an input image should be enhanced before tone-mapping. For example <b>-e=1.15</b> boosts contrast by 15%. Note that if a target display does not offer sufficient dynamic range, contrast may be enhanced only for selected tone-values (those that dominate in an image) or not enhanced at all.</dd> 
<dt><b>--white-y</b>=&lt;<i>float</i>&gt;, <b>-y</b>=&lt;<i>float</i>&gt;</dt> 
<dd>Tells the tone-mapper what luminance level in the input image should be mapped to the maximum luminance of a display. Since HDR images contain only relative luminance information, tone-mapper does not know how bright should be the scene. This option is meant to fix this problem by providing tone-mapper with the information what luminance level in an input image should be perceived as a diffuse white surface. Default is <i>none</i>, which means that no such mapping will be enforced and tone-mapper is free to find an optimal brightness for a given image. This is a recommended setting for HDR images. Setting <b>--white-y</b> could be necessary for dark scenes, which could be made too bright by the tone-mapper. The value of this parameter can be also passed in pfsstream as a tag <i>WHITE_Y</i>. pfstools 1.7 and newer sets set this tag automatically for LDR images. The command line option overrides the value of the pfstream tag.</dd> 
<dt><b>--fps</b>=&lt;<i>frames-per-second</i>&gt;, <b>-f</b>=&lt;<i>frames-per-second</i>&gt;</dt> 
<dd>Set the frame rate of the input sequence. Default is 25. Currently only 3 values are supported: 25, 30 and 60. This parameter controls temporal filter that makes sure the resulting sequence is coherent in time. This reduces the likelihood of a visible flicker.</dd> 
<dt><b>--output-tone-curve</b>=&lt;<i>file name</i>&gt;, <b>-o</b>=&lt;<i>file name</i>&gt;</dt> 
<dd>Write tone-curves to a text file. This option is mainly for debugging purposes, but can be used to visualize computed tone-curves. The tone-curve data is stored in a comma separated text file (CSV), consisting of three columns: frame number, log10 of input luminance factor, log10 of the resulting display luminance, and the pixel value (0-1).</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Print additional information during program execution.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Do not display progress report.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print list of commandline options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_mantiuk08 -d pd=crt | pfsout memorial.png</dt> 

<dd>Tone map memorial image for a CRT display and store the result in the PNG format.</dd></dl>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_mantiuk08 -d g=2.6:l=500:b=0.5:k=0.01:a=10 | pfsview</dt> 

<dd>Tone map memorial image for a display that has a 2.2 gamma, the peak luminance of 500 cd/m^2, the black level of 0.5 cd/m^2, the panel reflectivity of 1% (0.01) and is seen under the illumination of 10 lux.</dd></dl>
<dl> 
<dt>pfsin bridge.jpg --linear | pfsclamp --min 0.007 | pfstmo_mantiuk08 -v | pfsview</dt> 

<dd>Enhance the low-dynamic range image 'bridge' and view the result. pfsclamp command reduces noise for low code values.</dd></dl>
<p>pfsin frame%05d.exr | pfstmo_mantiuk08 -d pd=lcd_bright --fps 30 | pfsout out_frame%04d.png</p>
<dl> 
 
<dd>Tone-map video sequence at 30 frame-per-second frame rate.</dd>
</dl>
<dl> 
<dt>pfsin *.exr | pfstmo_mantiuk08 | pfsview</dt> 

<dd>Tone-map and display *.exr HDR images in the current directory.</dd></dl>
<dl> 
<dt>pfsin *.exr | pfstmo_mantiuk06 | pfsgamma -g 0.8 | pfstmo_mantiuk08 | pfsview</dt> 

<dd>It is possible to stack a TMO that sharpens images (pfstmo_mantiuk06) with the contrast preserving TMO (pfstmo_mantiuk08) to get new interesting results.</dd></dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
