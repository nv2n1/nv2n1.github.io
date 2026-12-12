---

title: "pamsistoaglyph(1)"
name: "pamsistoaglyph"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamsistoaglyph/"
description: "pamsistoaglyph – convert a single-image stereogram to a red/cyan anaglyphic image"
---

<p> pamsistoaglyph &#8211; convert a single-image stereogram to a red/cyan anaglyphic image </p>
<h2>SYNOPSIS</h2>
<p> <code>pamsistoaglyph</code> [&#8211;<code>invert</code>] [&#8211;<code>sep</code>=<i>number</i>] [&#8211;<code>minsep</code>=<i>number</i>] [&#8211;<code>gray</code>=<i>number</i>] [<i>in_netpbmfile</i> </p>
<p> All options can be abbreviated to their shortest unique prefix. You may use either white space or an equals sign between an option name and its value. </p>
<h2>DESCRIPTION</h2>
<p> This program is part of <code><a href="/docs/linux/man/1-netpbm/">Netpbm</a></code>(1) </p>
<p> <code>pamsistoaglyph</code> reads a Netpbm image as input and produces a Netpbm image as output. </p>
<p> <code>pamsistoaglyph</code> takes a single-image stereogram (SIS) such as those produced by <code><a href="/docs/linux/man/1-pamstereogram/">pamstereogram</a></code>(1) </p>
<p> and converts it to a red/cyan anaglyphic image such as those produced by <code><a href="/docs/linux/man/1-ppm3d/">ppm3d</a></code>(1) Many people have trouble tricking their eyes into focusing beyond the image in front of them and are therefore unable to perceive the 3-D shape hidden within a single-image stereogram. Anaglyphic stereograms are easier to perceive in 3-D but require a pair of red/cyan glasses such as those often used to watch 3-D movies. The goal of <code>pamsistoaglyph</code> is to help people who have trouble viewing single-image stereograms see the intriguing 3-D effect. </p>
<p> <code>pamsistoaglyph</code> can convert single-image random-dot stereograms (SIRDS), wallpaper stereograms, and even dual-image stereograms to anaglyphic images. </p>
<h2>OPTIONS</h2>
<p> For most images, no command-line options need to be specified. The following options are available, however, for unusual circumstances: </p>
<dl>
<dt><code>--invert</code></dt>
<dd> Swap the left- and right-eye<br/>
&nbsp;images.&nbsp;<code>pamsistoaglyph</code>&nbsp;assumes that its input<br/>
&nbsp;represents a wall-eyed stereogram and generates the anaglyphic<br/>
&nbsp;image accordingly. If the generated image appears to recede into<br/>
&nbsp;the page where it should pop out of the page&nbsp;(and vice versa),<br/>
&nbsp;this typically implies that the input image represents a<br/>
&nbsp;cross-eyed stereogram. Use&nbsp;<code>--invert</code>&nbsp;to correct<br/>
&nbsp;the image depth. </dd>
<dt><code>--sep</code>=<i>number</i></dt>
<dd> Specify the distance in pixels between the left- and right-eye<br/>
&nbsp;images. Essentially, this corresponds to the distance between<br/>
&nbsp;repetitions of the background pattern.&nbsp;&nbsp;The&nbsp;<code>--sep</code><br/>
&nbsp;option should rarely be necessary<br/>
&nbsp;as&nbsp;<code>pamsistoaglyph</code>&nbsp;is fairly good at determining<br/>
&nbsp;automatically the eye-separation distance. </dd>
<dt><code>--minsep</code>=<i>number</i></dt>
<dd> This option is similar to <code>--sep</code> but<br/>
&nbsp;constrains&nbsp;<code>pamsistoaglyph</code>&nbsp;only to<br/>
&nbsp;a&nbsp;<i>minimum</i>&nbsp;eye-separation distance. Any distance larger<br/>
&nbsp;than&nbsp;<i>number</i>&nbsp;is acceptable.&nbsp;&nbsp;The&nbsp;<code>--minsep</code><br/>
&nbsp;option should rarely be necessary<br/>
&nbsp;as&nbsp;<code>pamsistoaglyph</code>&nbsp;is fairly good at determining<br/>
&nbsp;automatically the eye-separation distance.&nbsp;&nbsp;The default value for<br/>
&nbsp;the minimum eye-separation distance is 10%&nbsp;of the image width;<br/>
&nbsp;this value seems to work well in practice. </dd>
<dt><code>--gray</code>=<i>number</i></dt>
<dd> Limit the number of gray levels to use when searching for the<br/>
&nbsp;optimal eye-separation<br/>
&nbsp;distance.&nbsp;&nbsp;Because&nbsp;<code>pamsistoaglyph</code>&nbsp;looks for<br/>
&nbsp;repeated patterns, it is vulnerable to being confused by slight<br/>
&nbsp;variations in color.&nbsp;&nbsp;By reducing the input image to grayscale and<br/>
&nbsp;capping the number of gray levels,<br/>
&nbsp;<code>pamsistoaglyph</code>&nbsp;ameliorates the effects of<br/>
&nbsp;unintentional color variations&nbsp;(such as those caused by conversion<br/>
&nbsp;from a low-quality JPEG image, for example). The default of 63<br/>
&nbsp;seems to work well so the&nbsp;<code>--gray</code>&nbsp;option should<br/>
&nbsp;rarely be necessary. </dd>
</dl>
<h2>NOTES</h2>
<p> The registration algorithm used by <code>pamsistoaglyph</code> was developed specifically for this program. As far as the author knows, there are no existing algorithms for converting stereograms to anaglyphs. The algorithm works as follows: </p>
<dl>
<dt>&bull;</dt>
<dd> Convert the image to grayscale to increase the ability to identify<br/>
&nbsp;matches. </dd>
<dt>&bull;</dt>
<dd> Count the number of pixels that match <i>N</i> pixels ahead in the<br/>
&nbsp;image for all&nbsp;<i>N</i>&nbsp;in&nbsp;[1,&nbsp;<i>width</i>/2]. </dd>
<dt>&bull;</dt>
<dd> Maintain a running mean (&amp;mu;) and standard deviation (&amp;sigma;) of<br/>
&nbsp;the number of matched pixels. </dd>
<dt>&bull;</dt>
<dd> Store the <i>N</i> corresponding to each spike in the number of<br/>
&nbsp;matched pixels. A spike is defined as a tally that exceeds the<br/>
&nbsp;mean plus one, two, or three standard deviations. Only the first<br/>
&nbsp;spike of a given standard-deviation multiplier is stored. </dd>
<dt>&bull;</dt>
<dd> If a tally greater than &amp;mu;+3&amp;sigma; was encountered, return the<br/>
&nbsp;corresponding&nbsp;<i>N</i>. If not, then if a tally greater than<br/>
&nbsp;&amp;mu;+2&amp;sigma;&nbsp;was encountered, return the<br/>
&nbsp;corresponding&nbsp;<i>N</i>. If not, then if a tally greater than<br/>
&nbsp;&amp;mu;+&amp;sigma;&nbsp;was encountered, return the<br/>
&nbsp;corresponding&nbsp;<i>N</i>. If not, then return the&nbsp;<i>N</i>&nbsp;that<br/>
&nbsp;produces the minimum average distance between matched pixels<br/>
&nbsp;(i.e.,&nbsp;<i>#matches</i>&nbsp;divided by&nbsp;<i>#pixels</i>). If no<br/>
&nbsp;such&nbsp;<i>N</i>&nbsp;exceeds the minimum allowable eye-separation value,<br/>
&nbsp;return zero to indicate failure. </dd>
<dt>&bull;</dt>
<dd> If the algorithm returned zero, rerun the algorithm independently<br/>
&nbsp;on each row of the input image and return the median of<br/>
&nbsp;all&nbsp;<i>N</i>&nbsp;that exceed the minimum allowable eye-separation<br/>
&nbsp;value. If no such&nbsp;<i>N</i>&nbsp;exists, abort with an error<br/>
&nbsp;message. </dd>
</dl>
<h2>HISTORY</h2>
<p> Scott Pakin wrote <code>pamsistoaglyph</code> in April 2009. It first appeared in Netpbm in Release 10.47 (June 2009). </p>
<h2>AUTHOR</h2>
<p> Copyright (C) 2009 Scott Pakin, <i>scott+pbm [at] pakin.org.</i> </p>
<h2>SEE ALSO</h2>
<dl>
<dt>&bull;</dt>
<dd>
<p> <code><a href="/docs/linux/man/1-pamstereogram/">pamstereogram</a></code>(1) </p>
</dd><dt>&bull;</dt>
<dd>
<p> <code><a href="/docs/linux/man/1-ppm3d/">ppm3d</a></code>(1) ,</p>
</dd><dt>&bull;</dt>
<dd>
<p> <a rel="nofollow" href="http://en.wikipedia.org/wiki/Stereogram">http://en.wikipedia.org/wiki/Stereogram</a> </p>
</dd></dl>
