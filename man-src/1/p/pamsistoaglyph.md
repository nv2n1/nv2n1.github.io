---

title: "pamsistoaglyph(1)"
name: "pamsistoaglyph"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamsistoaglyph/"
description: "pamsistoaglyph – convert a single-image stereogram to a red/cyan anaglyphic image"
---

<p>pamsistoaglyph – convert a single-image stereogram to a red/cyan anaglyphic image</p>

 <h2>SYNOPSIS</h2>
<p>pamsistoaglyph [--invert] [--sep=number] [--minsep=number] [--gray=number] [in_netpbmfile</p><p>All options can be abbreviated to their shortest unique prefix. You may use either white space or an equals sign between an option name and its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamsistoaglyph</b> reads a Netpbm image as input and produces a Netpbm image as output.</p>
<p><b>pamsistoaglyph</b> takes a single-image stereogram (SIS) such as those produced by <b><a href="/docs/linux/man/1-pamstereogram/">pamstereogram</a></b>(1) and converts it to a red/cyan anaglyphic image such as those produced by <b><a href="/docs/linux/man/1-ppm3d/">ppm3d</a></b>(1). Many people have trouble tricking their eyes into focusing beyond the image in front of them and are therefore unable to perceive the 3-D shape hidden within a single-image stereogram. Anaglyphic stereograms are easier to perceive in 3-D but require a pair of red/cyan glasses such as those often used to watch 3-D movies. The goal of <b>pamsistoaglyph</b> is to help people who have trouble viewing single-image stereograms see the intriguing 3-D effect.</p>
<p><b>pamsistoaglyph</b> can convert single-image random-dot stereograms (SIRDS), wallpaper stereograms, and even dual-image stereograms to anaglyphic images.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamsistoaglyph</b> recognizes the following command line options:</p>
<p>For most images, no command-line options need to be specified. The following options are available, however, for unusual circumstances.</p>

<dl> 
<dt><b>--invert</b></dt> 
<dd>Swap the left- and right-eye <br/> images. <b>pamsistoaglyph</b> assumes that its input <br/> represents a wall-eyed stereogram and generates the anaglyphic <br/> image accordingly. If the generated image appears to recede into <br/> the page where it should pop out of the page (and vice versa), <br/> this typically implies that the input image represents a <br/> cross-eyed stereogram. Use <b>--invert</b> to correct <br/> the image depth.  </dd> 
<dt><b>--sep</b>=<i>number</i></dt> 
<dd>Specify the distance in pixels between the left- and right-eye <br/> images. Essentially, this corresponds to the distance between <br/> repetitions of the background pattern. The <b>--sep</b> <br/> option should rarely be necessary <br/> as <b>pamsistoaglyph</b> is fairly good at determining <br/> automatically the eye-separation distance.  </dd> 
<dt><b>--minsep</b>=<i>number</i></dt> 
<dd>This option is similar to <b>--sep</b> but <br/> constrains <b>pamsistoaglyph</b> only to <br/> a <i>minimum</i> eye-separation distance. Any distance larger <br/> than <i>number</i> is acceptable. The <b>--minsep</b> <br/> option should rarely be necessary <br/> as <b>pamsistoaglyph</b> is fairly good at determining <br/> automatically the eye-separation distance. The default value for <br/> the minimum eye-separation distance is 10% of the image width; <br/> this value seems to work well in practice.  </dd> 
<dt><b>--gray</b>=<i>number</i></dt> 
<dd>Limit the number of gray levels to use when searching for the <br/> optimal eye-separation <br/> distance. Because <b>pamsistoaglyph</b> looks for <br/> repeated patterns, it is vulnerable to being confused by slight <br/> variations in color. By reducing the input image to grayscale and <br/> capping the number of gray levels, <br/> <b>pamsistoaglyph</b> ameliorates the effects of <br/> unintentional color variations (such as those caused by conversion <br/> from a low-quality JPEG image, for example). The default of 63 <br/> seems to work well so the <b>--gray</b> option should <br/> rarely be necessary.    </dd>
</dl> <h2>NOTES</h2>
<p>The registration algorithm used by <b>pamsistoaglyph</b> was developed specifically for this program. As far as the author knows, there are no existing algorithms for converting stereograms to anaglyphs. The algorithm works as follows:</p>

<ul> <li>Convert the image to grayscale to increase the ability to identify <br/> matches.  </li> <li>Count the number of pixels that match <i>N</i> pixels ahead in the <br/> image for all <i>N</i> in [1, <i>width</i>/2].  </li> <li>Maintain a running mean (mu) and standard deviation (sigma) of <br/> the number of matched pixels.  </li> <li>Store the <i>N</i> corresponding to each spike in the number of <br/> matched pixels. A spike is defined as a tally that exceeds the <br/> mean plus one, two, or three standard deviations. Only the first <br/> spike of a given standard-deviation multiplier is stored.  </li> <li>If a tally greater than mu+3sigma was encountered, return the <br/> corresponding <i>N</i>. If not, then if a tally greater than <br/> mu+2sigma was encountered, return the <br/> corresponding <i>N</i>. If not, then if a tally greater than <br/> mu+sigma was encountered, return the <br/> corresponding <i>N</i>. If not, then return the <i>N</i> that <br/> produces the minimum average distance between matched pixels <br/> (i.e., <i>#matches</i> divided by <i>#pixels</i>). If no <br/> such <i>N</i> exceeds the minimum allowable eye-separation value, <br/> return zero to indicate failure.  </li> <li>If the algorithm returned zero, rerun the algorithm independently <br/> on each row of the input image and return the median of <br/> all <i>N</i> that exceed the minimum allowable eye-separation <br/> value. If no such <i>N</i> exists, abort with an error <br/> message.   </li>
</ul> <h2>HISTORY</h2>
<p>Scott Pakin wrote <b>pamsistoaglyph</b> in April 2009. It first appeared in Netpbm in Release 10.47 (June 2009).</p>

 <h2>AUTHOR</h2>
<p>Copyright (C) 2009 Scott Pakin, <i>scott+pbm@pakin.org</i></p>

 <h2>SEE ALSO</h2>
<ul> <li><b><a href="/docs/linux/man/1-pamstereogram/">pamstereogram</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-ppm3d/">ppm3d</a></b>(1),</li> <li><a href="http://en.wikipedia.org/wiki/Stereogram">http://en.wikipedia.org/wiki/Stereogram</a> </li>
</ul> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamsistoaglyph.html</b></dd>
</dl>
