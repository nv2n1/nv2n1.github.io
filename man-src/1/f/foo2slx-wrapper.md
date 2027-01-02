---
title: "foo2slx-wrapper(1)"
name: "foo2slx-wrapper"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2slx-wrapper/"
description: "foo2slx-wrapper – Convert Postscript into a SLX printer stream"
---

<p>foo2slx-wrapper – Convert Postscript into a SLX printer stream</p> <h2>SYNOPSIS</h2>
<pre><code>foo2slx-wrapper [options] [ps-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>foo2slx-wrapper</b> is a Foomatic compatible printer wrapper for the <b>foo2slx</b> printer driver. This script reads a Postscript <i>ps-file</i> or standard input and converts it to Software Imaging K.K. SLX printer format for driving the Lexmark C500 network color laser printer and other SLX-based printers.</p>
<p>This script can be used in a standalone fashion, but is intended to be called from a printer spooler system which uses the Foomatic printer database.</p>
 <h2>COMMAND LINE OPTIONS</h2> <h3>Normal Options</h3>
<p>These are the options used to select the parameters of a print job that are usually controlled on a per job basis.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Print in color (else monochrome).</dd> 
<dt><b>-m </b><i>media</i></dt> 
<dd>Media code to send to printer [0]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td>SLX</td> </tr> <tr> <td>plain</td> <td style="text-align: right;">0</td> </tr> <tr> <td>transparency</td> <td style="text-align: right;">1</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">2</td> </tr> <tr> <td>thick1</td> <td style="text-align: right;">3</td> </tr> <tr> <td>envelope1</td> <td style="text-align: right;">4</td> </tr> <tr> <td>thin</td> <td style="text-align: right;">5</td> </tr> <tr> <td>thick2</td> <td style="text-align: right;">6</td> </tr> <tr> <td>envelope2</td> <td style="text-align: right;">7</td> </tr> <tr> <td>middle</td> <td style="text-align: right;">8</td> </tr> <tr> <td>special</td> <td style="text-align: right;">9</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper size code to send to printer [6]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">6</td> <td style="border-right-style: solid;">letter</td> <td style="text-align: right;">2</td> <td>A4</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">9</td> <td style="border-right-style: solid;">legal</td> <td style="text-align: right;">4</td> <td>B5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">8</td> <td style="border-right-style: solid;">executive</td> <td style="text-align: right;">5</td> <td>B5iso</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">10</td> <td style="border-right-style: solid;">env #10</td> <td style="text-align: right;">11</td> <td>env DL</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [1200x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (Input Slot) code to send to printer [0]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">0</td> <td style="border-right-style: solid;">auto</td> <td style="text-align: right;">1</td> <td>cassette1</td> </tr> </table> </dd> 
<dt><b>-2 -3 -4 -5 -6 -8 -9 -10 -12 -14 -15 -16 -18</b></dt> 
<dd>Print in N-up. Requires the <b>psutils</b> package.</dd> 
<dt><b>-o </b><i>orient</i></dt> 
<dd>Orientation used for N-up. <table> <tr> <td>Portrait</td> <td>-op</td> <td>(normal)</td> </tr> <tr> <td>Landscape</td> <td>-ol</td> <td>(rotated 90 degrees anticlockwise)</td> </tr> <tr> <td>Seascape</td> <td>-os</td> <td>(rotated 90 degrees clockwise)</td> </tr> </table> </dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2slx</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [varies with paper size]. The defaults should work on the 2200DL and 2300DL, and have not been tested on any other printers.</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [varies with paper size]. The defaults should work on the 2200DL and 2300DL, and have not been tested on any other printers.</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send the logical clipping values from -u/-l in the ZjStream. <b>foo2slx-wrapper</b> always runs Ghostscript with the ideal page dimensions, so that the scale of the image is correct, regardless whether or not the printer has unprintable regions. This option is used to move the position of the clipped image back to where it belongs on the page. The default is to send the amount which was clipped by -u and -l, and should be good in most cases. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd>
</dl> <h3>Color Tweaking Options</h3>
<p>These are the options used to control the quality of color output. Color correction is currently a WORK IN PROGRESS.</p>
<dl> 
<dt><b>-g </b><i>gsopts</i></dt> 
<dd>Additional options to pass to Ghostscript, such as -g“-dDITHERPPI=nnn”, etc. This option may appear more than once.</dd> 
<dt><b>-G </b><i>profile.icm</i></dt> 
<dd>Convert <i>profile.icm</i> to a Postscript color rendering dictionary (CRD) using <b>foo2zjs-icc2ps</b> and adjust the printer colors by using the Postscript <b>setcolorrendering</b> operator. (WORK IN PROGRESS).</dd> 
<dt><b>-G </b><i>gamma-file.ps</i></dt> 
<dd>Prepend <i>gamma-file.ps</i> to the Postscript input to perform color correction using the <b>setcolortransfer</b> Postscript operator. For example, the file might contain: <br/> {0.333 exp} {0.333 exp} {0.333 exp} {0.333 exp} setcolortransfer</dd> 
<dt><b>-I </b><i>intent</i></dt> 
<dd>Select profile intent from the ICM file. 0=Perceptual, 1=Colorimetric, 2=Saturation, 3=Absolute. Default is 0 (perceptual).</dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2slx</b> and its wrapper.</p>
<dl> 
<dt><b>-S </b><i>plane</i></dt> 
<dd>Output just a single color plane from a color print and print it on the black plane. The default is to output all color planes. <table> <tr> <td>1</td> <td>Cyan</td> </tr> <tr> <td>2</td> <td>Magenta</td> </tr> <tr> <td>3</td> <td>Yellow</td> </tr> <tr> <td>4</td> <td>Black</td> </tr> </table> </dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a monochrome ZjStream from a Postscript document, examine it, and then print it using a RAW print queue:</p>
 <pre>foo2slx-wrapper testpage.ps &gt; testpage.zm
slxdecode &lt; testpage.zm
lpr -P raw testpage.zm</pre> <p>Create a color ZjStream stream from a Postscript document:</p>
 <pre>foo2slx-wrapper -c testpage.ps &gt; testpage.zc</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2slx-wrapper</b></p> <h2>SEE ALSO</h2>
<p><b>foo2slx</b>(1), <b>slxdecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2slx.rkkda.com/</p>
