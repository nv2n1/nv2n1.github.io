---

title: "pamtosvg(1)"
name: "pamtosvg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamtosvg/"
description: "pamtosvg – convert a Netpbm image to a SVG (Scalable Vector Graphics) image"
---

<p>pamtosvg – convert a Netpbm image to a SVG (Scalable Vector Graphics) image</p>
 <h2>SYNOPSIS</h2>
<p>pamtosvg</p><p>[-background-color=colorname] [-centerline] [-corner-threshold=angle] [-corner-always-threshold=angle] [-corner-surround=integer] [-tangent-surround=integer] [-error-threshold=float] [-filter-iterations=count] [-line-reversion-threshold=float] [-line-threshold=float] [-width-weight-factor=float] [-preserve-width] [-remove-adjacent-corners] [-log] [-report-progress] [pnmfile]</p><p>Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamtosvg</b> reads a PNM image as input and produce an SVG (Scalable Vector Graphics) image as output. Thus, it traces curves in the input image and creates a set of splines that represent the image.</p>
<p>SVG is a vector image format, which means it describes curves that compose an image. By contrast, PNM is a raster format, which means it describes dots that compose an image. The main practical difference between the two types is that you can scale vector images better. A vector image also takes a lot less data to describe an image if the image is composed of simple curves.</p>
<p>That means it is really an understatement to say that <b>pamtosvg</b> is an image format converter. It's really an image tracer. Its main job is to trace a raster image and find the lines in it. It then represents its findings in SVG format.</p>
<p><b>pamtosvg</b> does the same kind of thing that StreamLine, CorelTrace, and Autotrace do. It is in fact derived from Autotrace.</p>
<p>SVG is a gigantic format, capable of amazing things. <b>pamtosvg</b> exploits only a morsel of it. The SVG image produced by <b>pamtosvg</b> consists of a single &lt;svg&gt; element, which has a &quot;width&quot; attribute and a &quot;height&quot; attribute. The value of that element is composed of &lt;path&gt; elements. That's it.</p>
<p>In the SVG output, distances are unitless, with one unit corresponding to one pixel of the input.</p>
<p>So that <b>pamtosvg</b> will find simple curves in the image, you may want to remove speckles from it with <b>pbmclean</b> and consolidate multiple shades into single colors with <b>pnmquant</b> first.</p>
<p>For more information on SVG, see <a href="http://www.w3.org/Graphics/SVG/">the Worldwide Web Consortium's SVG web page</a> .</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamtosvg</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-background-color=</b><i>colorname</i></dt> 
<dd>Treat the specified color as the background color and ignore it. <p>If you don't specify this option, <b>pamtosvg</b> does not recognize any background color.</p> <p>Specify the color (<i>colorname</i>) as described for the <a href="libnetpbm_image.html#colorname">argument of the <b>pnm_parsecolor()</b> library routine</a> .</p>  </dd> 
<dt><b>-centerline</b></dt> 
<dd>Trace an object's centerline. <p>By default, <b>pamtosvg</b> traces an object's outline.</p>  </dd> 
<dt><b>-corner-always-threshold=</b><i>angle</i></dt> 
<dd>Consider any angle at a pixel which falls below angle <i>angle</i> (in decimal floating point degrees) as a corner, even if it is bordered by other corner pixels. Default is 60 degrees.  </dd> 
<dt><b>-corner-surround=</b><i>integer</i></dt> 
<dd>Consider the specified number of pixels on either side of a point when determining if that point is a corner. Default is 4.  </dd> 
<dt><b>-corner-threshold=</b><i>angle</i></dt> 
<dd>Consider any pixel which forms an angle with its predecessors and successors that is smaller than <i>angle</i> (in decimal floating point degrees) as a corner. Default is 100.  </dd> 
<dt><b>-error-threshold=</b><i>float</i></dt> 
<dd>Subdivide fitted curves that are offset by a number of pixels exceeding the specified number. Default is 2.0.  </dd> 
<dt><b>-filter-iterations=</b><i>integer</i></dt> 
<dd>Smooth the curve the specified number of times prior to fitting Default is 4.  </dd> 
<dt><b>-line-reversion-threshold=</b><i>float</i></dt> 
<dd>When a spline is closer to a straight line than the specified real number weighted by the square of the curve length, maintain it as a straight line, even if it is a list with curves. <p>Default is .01.</p>  </dd> 
<dt><b>-line-threshold=</b><i>float</i></dt> 
<dd>If a spline does not deviate from the straight line defined by its endpoints by more than the specified number of pixels, then treat it as a straight line. <p>Default is 1.</p>  </dd> 
<dt><b>-log</b></dt> 
<dd>Create a log of the curve tracing process (suitable for debugging). Put it in the file named <i>inputfile</i><b>.log</b> in the current directory, where <i>inputfile</i> is the root of the input file name, or &quot;pamtosvg&quot; if the input is from Standard Input or a file with a weird name.  </dd> 
<dt><b>-preserve-width</b></dt> 
<dd>Preserve line width prior to thinning. Meaningful only with <b>-centerline</b>.  </dd> 
<dt><b>remove-adjacent-corners</b></dt> 
<dd>Remove adjacent corners.  </dd> 
<dt><b>-report-progress</b></dt> 
<dd>Report the progress of the tracing to Standard Error as it happens.  </dd> 
<dt><b>-tangent-surround</b></dt> 
<dd>Consider the specified number of points to either side of a point when computing the tangent at that point. Default is 3.  </dd> 
<dt><b>-width-weight-factor</b></dt> 
<dd>Weight factor for fitting the linewidth.    </dd>
</dl> <h2>APPLICATION NOTES</h2>
<p>A convenient way to view an SVG document is with a web browser. Many understand a file whose name ends in &quot;.svg&quot; to be an SVG image and can render it.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pnmquant/">pnmquant</a></b>(1), <b><a href="/docs/linux/man/1-pbmclean/">pbmclean</a></b>(1), <b>pnm</b>(1), <a href="http://autotrace.sourceforge.net">Autotrace</a> </p>
 <h2>HISTORY</h2>
<p><b>pamtosvg</b> was added to Netpbm in Version 10.33 (March 2006).</p>
<p>The core of <b>pamtosvg</b> -- the curve tracing logic -- was taken nearly unmodified from Martin Weber's Autotrace program. That program duplicates a lot of Netpbm function, so <b>pamtosvg</b> is a much leaner program.</p>
<p>Bryan Henderson created <b>pamtosvg</b>, basically just by adapting Autotrace to Netpbm.</p>
<p>Autotrace was first released in 2000 and updates were released through 2002. A number of people wrote the code in it, but Masatake Yamato and Martin Weber appear to be the principal creators of it.</p>
<p>As of June 2006, there was a <a href="http://autotrace.sourceforge.net">Sourceforge project</a> for it.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamtosvg.html</b></dd>
</dl>
