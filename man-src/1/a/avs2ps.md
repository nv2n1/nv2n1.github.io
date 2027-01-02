---
title: "avs2ps(1)"
name: "avs2ps"
section: "1"
letter: "a"
url: "/docs/linux/man/1-avs2ps/"
description: "avs2ps – convert AVS image input on stdin to monochrome PostScript on stdout"
---

<p>avs2ps – convert AVS image input on stdin to monochrome PostScript on stdout</p>
 <h2>SYNOPSIS</h2>
<p>avs2ps [-b] [-dpi xxx] &lt; infile.avs &gt; outfile.ps</p><p>avs2ps converts a 24-bit color image file in AVS format into a dithered monochrome PostScript image with the same number of pixels as the input file. avs2ps may be used as a filter for the output of the render program to produce a PostScript file directly.</p><p>avs2ps is machine independent, and does not impose restrictions on the tile size in the original image. It supersedes the programs molras3d and hdither in the viewtools package.</p><h2>EXAMPLES</h2>
<p>Produce an unbordered black &amp; white image suitable for printing on a 300 dpi PostScript printer.</p>
<p> <br/> render &lt; infile.r3d | avs2ps &gt; image.ps</p>
<p>Add a border, and prepare image for a 400dpi printer</p>
<p> <br/> render &lt; infile.r3d | avs2ps -b -dpi 400 &gt; image.ps</p> <h2>OPTIONS</h2>
<p><b>-b</b></p>
<p>Draw a border around the figure. By default <i>avs2ps</i> will produce a borderless image 0.5 inch in from the bottom left of the page.</p>
<p><b>-dpi xxx</b></p>
<p>By default <i>avs2ps</i> writes header records into the PostScript output file which are correct for a 300dpi printer (e.g. an HP IIIsi). If there is a mis-match between the header records and the actual resolution of the printer the image quality is substantially degraded. This option allows one to specify a different printer resolution (e.g. -dpi 400 for a Next printer, or -dpi 95 for GhostScript on a 1280x1024 workstation screen).</p>
 <h2>DESCRIPTION</h2>
<p><i>avs2ps</i> converts the input stream to a grey scale image and then applies an empirical algorithm for dithering and error propagation to produce a monochrome output image.</p>
 <h2>SOURCE</h2>
<p><b>anonymous ftp site:	</b> <br/> ftp.bmsc.washington.edu</p>
<p><b>web URL:</b> <br/> http://www.bmsc.washington.edu/raster3d/raster3d.html</p>
<p><b>contact:		</b> <br/> Ethan A Merritt <br/> University of Washington, Seattle WA 98195 <br/> merritt@u.washington.edu</p>
 <h2>SEE ALSO</h2>
<p>render(l), raster3d(l), avs</p> <h2>AUTHORS</h2>
<p>Ethan A Merritt. <br/> Dithering algorithm derived from code by Randy Read and Albert Berghuis.</p>
