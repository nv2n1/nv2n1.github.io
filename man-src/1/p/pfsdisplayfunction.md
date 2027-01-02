---
title: "pfsdisplayfunction(1)"
name: "pfsdisplayfunction"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsdisplayfunction/"
description: "pfsdisplayfunction – Apply display function to color or gray-scale images"
---

<p>pfsdisplayfunction – Apply display function to color or gray-scale images</p> <h2>SYNOPSIS</h2>
<pre><code>pfsdisplayfunction [--display-function &lt;df-spec&gt;] [--to-pixels | --to-luminance] [--help] [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to convert pixel values to luminance / radiance units displayed on a monitor or to perform inverse conversion. This command is useful in combination with the HDR-VDP to convert LDR images to luminance maps representing images shown on a particular display. The display function specification is identical to the specification used in the <i>pfstmo_mantiuk08</i> tone mapping operator (from the pfstmo package).</p>
<p>If neither --<b>to-luminance</b> nor --<b>to-pixels</b> option is specified, the appropriate conversion direction will be deducted from the LUMINANCE tag in the pfs stream.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--<b>to-luminance</b>, -<b>l</b></dt> 
<dd>Convert pixel values to absolute luminance / radiance units. For RGB images the same display function is applied in each color channel.</dd> 
<dt>--<b>to-pixels</b>, -<b>p</b></dt> 
<dd>Convert absolute luminance / radiance units to pixel values. For RGB images the same display function is applied in each color channel.</dd> 
<dt><b>--display-function</b> &lt;<i>df-spec</i>&gt;, <b>-d</b> &lt;<i>df-spec</i>&gt;</dt> 
<dd>The display function describes how output luminance of a display changes with pixel values. If no parameter is given, the command assumes <b>-df pd=lcd</b> (see <i>Pre-defined display</i> below). There are several ways to specify the display function:</dd> 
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
 
<dd>This is the most accurate specification of the display response function, but requires measuring it with a luminance meter. The lookup table should account also for ambient light, so that it is recommended to use the luminance meter that can measure screen luminance from a distance, such as Minolta LS-100 (as opposed to those that use rubber tube touching a display that eliminates the influence of ambient light). The &lt;file&gt; must be a comma-separated text file in a format (CSV) with two columns: first column represents pixel values (from 0.0 to 1.0) and the second physical luminance in cd/m^2. Both the pixel value and the luminance should increase in each raw.</dd></dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin barbara.jpg | pfsdisplayfunction -l -d pd:crt -v | pfsout barbara_crt.hdr</dt> 

<dd>Convert barbara.jpg image from pixel values to a luminance map of the image shown on a CRT monitor and store the map as an HDR image.</dd></dl> <h2>SEE ALSO</h2>
<p><b>pfsgamma</b>(1) <b>pfstmo_mantiuk08</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
