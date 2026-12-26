---

title: "pampaintspill(1)"
name: "pampaintspill"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pampaintspill/"
description: "pampaintspill – smoothly spill colors into the background"
---

<p>pampaintspill – smoothly spill colors into the background</p>
 <h2>SYNOPSIS</h2>
<p>pampaintspill [--bgcolor=color] [--wrap] [--all] [--downsample=number] [--near=number] [--power=number] [filename] [-randomseed=integer]</p><p>Minimum unique abbreviations of option are acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pampaintspill</b> produces a smooth color gradient from all of the non-background-colored pixels in an input image, effectively &quot;spilling paint&quot; onto the background. <b>pampaintspill</b> is similar to <b>pamgradient</b> but differs in the following characteristics:</p>

<ul> <li><b>pampaintspill</b> accepts any number of paint <br/> sources (non-background-colored pixels), which can lie anywhere <br/> on the canvas. <b>pamgradient</b> accepts exactly <br/> four paint sources, one in each corner of the image.  </li> <li><b>pampaintspill</b> requires an input image while <br/> <b>pamgradient</b> generates a new image from <br/> scratch.  </li> <li><b>pampaintspill</b> can produce tileable output and <br/> can control how tightly the gradient colors bind to their source <br/> pixels.  </li>
</ul>
<p>Results are generally best when the input image contains just a few, crisp spots of color. Use your drawing program's pencil tool - as opposed to a paintbrush or airbrush tool - with a small nib.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pampaintspill</b> recognizes the following command line options:</p>

<dl> 
<dt><b>--bgcolor</b>=<i>color</i></dt> 
<dd> <p>Explicitly specify the background color. <i>color</i> can be <br/> specified using any of the formats accepted by the <a href="libnetpbm_image.html#colorname">pnm_parsecolor() library routine</a> such as red or #ff0000. If <br/> <b>--bgcolor</b> is not specified, <b>pampaintspill</b> makes an <br/> educated guess about the background color based on the colors in the <br/> image's corners.</p>  </dd> 
<dt><b>--wrap</b></dt> 
<dd> <p>Allow gradients to wrap around image borders. That is, colors <br/> that spill off the right side of the image reappear on the left side of <br/> the image and likewise for left/right, top/bottom, and <br/> bottom/top. <b>--wrap</b> makes images tileable, which is nice for <br/> producing desktop backgrounds.</p>  </dd> 
<dt><b>--all</b></dt> 
<dd> <p>Recolor all pixels, not just background pixels. Normally, <br/> non-background-colored pixels in the input image appear unmodified in <br/> the output image. With <b>--all</b>, <i>all</i> pixels are colored <br/> based on their distance from all of the (other) non-background-colored <br/> pixels.</p>  </dd> 
<dt><b>--downsample</b>=<i>number</i></dt> 
<dd> <p>Ignore all but <i>number</i> non-background-colored pixels. <br/> When a large number of pixels in the input image differ in color from <br/> the background, <b>pampaintspill</b> runs very slowly. The <br/> <b>--downsample</b> option randomly selects a given number of colored <br/> pixels to use as paint sources for the gradients and ignores the rest, <br/> thereby trading off image quality for speed of execution.</p>  </dd> 
<dt><b>--near</b>=<i>number</i></dt> 
<dd> <p>Consider only the nearest <i>number</i> paint sources when computing <br/> a pixel's new color. The default is to consider all paint sources. <br/> In most cases, <i>number</i> should be fairly small, or its impact <br/> will be minimal and execution time will increase unnecessarily. A <br/> value of 1 produces a coloring that looks a lot like a Voronoi <br/> diagram.</p> <p>This option was new in Netpbm 10.97 (December 2021).</p>  </dd> 
<dt><b>--power</b>=<i>number</i></dt> 
<dd> <p>Control how color intensity changes as a function of the <br/> distance from a paint source. The default value for <i>number</i> is <br/> -2.0, which means that intensity drops (because of the minus sign) with <br/> the square (because of the 2.0) of the distance from each paint <br/> source. -2.0 generally works well in practice, but other values can be <br/> specified for various special effects. With very small numbers of paint <br/> sources, -1.0 may produce subtler gradients, but these get muddier as <br/> the number of paint sources increases. Positive numbers (e.g., 1.0 and <br/> 2.0) make the paint sources stand out in the output image by pushing the <br/> gradients away from them.</p>  </dd> 
<dt><b>-randomseed=</b><i>integer</i></dt> 
<dd> <p>This is the seed for the random number generator that generates the <br/> pixels.</p> <p>Use this to ensure you get the same image on separate invocations.</p> <p>This option was new in Netpbm 10.94 (March 2021).</p>    </dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li><b><b>pamgradient</b></b>(1)</li> <li><b><b>ppmmake</b></b>(1),</li> <li><b><b>ppmrainbow</b></b>(1),</li> <li><b><b>pgmramp</b></b>(1),</li> <li><b><b>ppmpat</b></b>(1),</li> <li><b><b>pam</b></b>(1)   </li>
</ul> <h2>HISTORY</h2>
<p><b>pampaintspill</b> was new in Netpbm 10.50 (March 2010).</p>

 <h2>COPYRIGHT</h2>
<p>Copyright © 2010&amp;ndash;2021 Scott Pakin, <i></i><i>scott+pbm@pakin.org</i><i></i><i>.</i></p>
 <h2>Table Of Contents</h2>
<ul> <li>SYNOPSIS </li> <li>DESCRIPTION </li> <li>OPTIONS </li> <li>SEE ALSO </li> <li>HISTORY </li> <li>COPYRIGHT </li>
</ul> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pampaintspill.html</b></dd>
</dl>
