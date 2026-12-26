---

title: "pamditherbw(1)"
name: "pamditherbw"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamditherbw/"
description: "pamditherbw – dither grayscale image to black and white"
---

<p>pamditherbw – dither grayscale image to black and white</p>
 <h2>SYNOPSIS</h2>
<p>pamditherbw</p><p>[-floyd | -fs | -atkinson | -threshold | -hilbert | -dither8 | -d8 | -cluster3 | -c3 | -cluster4 | -c4 | -cluster8 | -c8]</p><p>[-value val]</p><p>[-clump size]</p><p>[-randomseed=integer]</p><p>[pamfile]</p><p>All options can be abbreviated to their shortest unique prefix.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamditherbw</b> dithers a grayscale image. Dithering means turning each shade of gray into a pattern of black and white pixels that, from a distance, look the same as the gray.</p>
<p>The input should be a PGM image or a PAM image of tuple type GRAYSCALE. However, <b>pamditherbw</b> doesn't check, so if you feed it e.g. a PPM image, it will produce arbitrary results (actually, it just takes the first channel of whatever you give it and treats it as if it represented gray levels).</p>
<p>The output is a PAM with tuple type BLACKANDWHITE. You can turn this into a PBM (if you need to use it with an older program that doesn't understand PAM) with <b>pamtopnm</b>.</p>
<p>To do the opposite of dithering, you can usually just scale the image down and then back up again with <b>pamscale</b>, possibly smoothing or blurring the result with <b>pnmsmooth</b> or <b>pnmconvol</b>. Or use the special case program <b>pbmtopgm</b>.</p>
<p>To dither a color image (to reduce the number of pixel colors), use <b>ppmdither</b>.</p>
<p>Another way to convert a grayscale image to a black and white image is thresholding. Thresholding is simply replacing each grayscale pixel with a black or white pixel depending on whether its brightness is above or below a threshold. That threshold might vary. Simple thresholding is a degenerate case of dithering, so <b>pamditherbw</b> does very simple thresholding with its <b>-threshold</b> option. But <b>pamthreshold</b> does more sophisticated thresholding.</p>
<p>If all you want is to change a PGM image with maxval 1 to a PBM image, <b>pamtopnm</b> will do that.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamditherbw</b> recognizes the following command line options:</p>
 <h3>Quantization Method</h3>
<p>The default quantization method is boustrophedonic Floyd-Steinberg error diffusion (<b>-floyd</b> or <b>-fs</b>).</p>
<p>Also available are simple thresholding (<b>-threshold</b>); Bayer's ordered dither (<b>-dither8</b>) with a 16x16 matrix; <a href="http://www.tinrocket.com/projects/programming/graphics/00158/"> <br/> Atkinson</a> ; and three different sizes of 45-degree clustered-dot dither (<b>-cluster3</b>, <b>-cluster4</b>, <b>-cluster8</b>).</p>
<p>A space filling curve halftoning method using the Hilbert curve is also available (<b>-hilbert</b>).</p>
<p>Floyd-Steinberg or Atkinson will almost always give the best looking results; however, looking good is not always what you want. For instance, you can use thresholding in a pipeline with the <b>pnmconvol</b>, for tasks such as edge and peak detection. And clustered-dot dithering gives a newspaper-ish look, a useful special effect.</p>
<p>Floyd-Steinberg is by far the more traditional, but <a href="http://www.tinrocket.com/projects/programming/graphics/00158/"> <br/> some claim</a> Atkinson works better.</p>
<p>The Hilbert curve method is useful for processing images before display on devices that do not render individual pixels distinctly (like laser printers). This dithering method can give better results than the dithering usually done by the laser printers themselves. The <b>-clump</b> option alters the number of pixels in a clump. Typically a PGM image will have to be scaled to fit on a laser printer page (2400 x 3000 pixels for an A4 300 dpi page), and then dithered to a PBM image before being converted to a postscript file. A printing pipeline might look something like:</p>

<pre>    pamscale -xysize 2400 3000 image.pgm | pamditherbw -hilbert |  \
      pamtopnm | pnmtops -scale 0.25 &gt; image.ps 
</pre>
 <h3>Other Options</h3>
<dl> 
<dt><b>-value</b></dt> 
<dd>This option alters the thresholding value for Floyd-Steinberg, Atkinson, and simple thresholding. It should be a real number between 0 and 1. Above 0.5 means darker images; below 0.5 means lighter.  </dd> 
<dt><b>-clump</b></dt> 
<dd>This option alters the number of pixels in a clump when the Hilbert curve method is used. This is usually an integer between 2 and 100 (default 5). Smaller clump sizes smear the image less and are less grainy, but seem to lose some grey scale linearity.  </dd> 
<dt><b>-randomseed=</b><i>integer</i></dt> 
<dd>The Floyd-Steiberg and Atkinson methods use random numbers to diffuse the error. This is the seed for the random number generator. The other methods do not employ random numbers and ignore this option. <p>Use this to ensure you get the same image on separate invocations.</p> <p>By default, <b>pamditherbw</b> uses a seed derived from the time of day and process ID, which gives you fairly uncorrelated results in multiple invocations.</p> <p>This option was new in Netpbm 10.45 (December 2008).</p>     </dd>
</dl> <h2>REFERENCES</h2>
<p>The only reference you need for this stuff is &quot;Digital Halftoning&quot; by Robert Ulichney, MIT Press, ISBN 0-262-21009-6.</p>
<p>The Hilbert curve space filling method is taken from &quot;Digital Halftoning with Space Filling Curves&quot; by Luiz Velho, Computer Graphics Volume 25, Number 4, proceedings of SIGRAPH '91, page 81. ISBN 0-89791-436-8</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pamtopnm/">pamtopnm</a></b>(1), <b><a href="/docs/linux/man/1-pgmtopgm/">pgmtopgm</a></b>(1), <b><a href="/docs/linux/man/1-pbmtopgm/">pbmtopgm</a></b>(1), <b><a href="/docs/linux/man/1-pamthreshold/">pamthreshold</a></b>(1), <b><a href="/docs/linux/man/1-pbmreduce/">pbmreduce</a></b>(1), <b><a href="/docs/linux/man/1-pnmconvol/">pnmconvol</a></b>(1), <b><a href="/docs/linux/man/1-pamscale/">pamscale</a></b>(1), <b>pam</b>(1), <b>pnm</b>(1),</p>
 <h2>HISTORY</h2>
<p><b>pamditherbw</b> was new in Netpbm 10.23 (July 2004), but is essentially the same program as <b>pgmtopbm</b> that has existed practically since the beginning. <b>pamditherbw</b> differs from its predecessor in that it properly adds brightnesses (using gamma transformations; <b>pgmtopbm</b> just adds them linearly) and that it accepts PAM input in addition to PGM and PBM and produces PAM output.</p>
<p><b>pamditherbw</b> obsoletes <b>pgmtopbm</b>.</p>
<p><b>-atkinson</b> was new in Netpbm 10.38 (March 2007).</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 1989 by Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamditherbw.html</b></dd>
</dl>
