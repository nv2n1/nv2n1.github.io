---
title: "i.colors.enhance(1)"
name: "i-colors-enhance"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-colors-enhance/"
description: "i.colors.enhance – Performs auto-balancing of colors for RGB images."
---

<p><i></i><b>i.colors.enhance</b> - Performs auto-balancing of colors for RGB images.</p> <h2>KEYWORDS</h2>
<p>imagery, RGB, satellite, colors</p> <h2>SYNOPSIS</h2>
<p>i.colors.enhance i.colors.enhance --help i.colors.enhance [-fprs] red=name green=name blue=name [strength=float] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-f</b></dt> 
<dd>Extend colors to full range of data on each channel</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve relative colors, adjust brightness only</dd> 
<dt><b>-r</b></dt> 
<dd>Reset to standard color range</dd> 
<dt><b>-s</b></dt> 
<dd>Process bands serially (default: run in parallel)</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>red</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of red channel</dd> 
<dt><b>green</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of green channel</dd> 
<dt><b>blue</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of blue channel</dd> 
<dt><b>strength</b>=<i>float</i></dt> 
<dd>Cropping intensity (upper brightness level) <br/> Options: <i>0-100</i> <br/> Default: <i>98</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.colors.enhance</i> auto-balances and enhances the color channels of a RGB image (e.g. from Landsat) to provide a more natural color mixture. Only the color table of each image band is modified, the base data remains untouched.</p>
<p>The module works by calculating a histogram for each color channel and removing an adjustable amount of outliers from either end before recalibrating the color scale with <i>r.colors</i>.</p>
<p>It will work with any 8-bit RGB imagery set and the script is easily modified to work with other datasets of greater band-depth.</p> <h2>NOTES</h2>
<p>Depending on the image, it may or may not be advantageous to use the <b>-p</b> flag to preserve the relative color scaling. You will have to experiment with the different options to find a setting that works best for your particular imagery.</p>
<p>The <b>strength</b> option should generally be set in the 90-99 range. The lower the number, the more saturated the image becomes. It represents the percentage cut-off for the top end of the color histogram curve. The lower end is fixed at 2% of the area under the curve.</p>
<p>For quicker execution of this module on large images you can achieve largely similar results by switching to a coarser resolution before the running of the module (using <i>g.region</i>) and then back to the original resolution afterwards.</p> <h2>EXAMPLE</h2>
<p>North Carolina sample dataset example with Landsat data: <br/>
</p>
<pre>g.region raster=lsat7_2002_10 -p
d.rgb blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30
d.barscale at=55.3125,93.125 bcolor=white text_pos=over
i.colors.enhance blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30 strength=95
d.rgb blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30
d.barscale at=55.3125,93.125 bcolor=white text_pos=over
</pre><p>Uncorrected RGB composite of Landsat ETM channels B/G/R</p>
<p>Color corrected RGB composite of Landsat ETM channels B/G/R</p> <h2>TODO</h2>
<p>The <b>strength</b> option requires further refinement.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>d.rgb,</i> <i>g.region,</i> <i>i.oif,</i> <i>r.colors,</i> <i>r.composite,</i> <i>r.univar</i> <i></i></p> <h2>AUTHORS</h2>
<p>Markus Neteler, Trento, Italy <br/> M. Hamish Bowman, Dept. Marine Science, Otago University, New Zealand</p> <h2>SOURCE CODE</h2>
<p>Available at: i.colors.enhance source code (history)</p>
<p>Latest change: Sunday Oct 19 00:09:21 2025 in commit: 5f20320dc7ec7bc36d9a8f45414d34349e1d9500</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
