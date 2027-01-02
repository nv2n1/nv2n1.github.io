---
title: "foo2hiperc-wrapper(1)"
name: "foo2hiperc-wrapper"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2hiperc-wrapper/"
description: "foo2hiperc-wrapper – Convert Postscript into a HIPERC printer stream"
---

<p>foo2hiperc-wrapper – Convert Postscript into a HIPERC printer stream</p> <h2>SYNOPSIS</h2>
<pre><code>foo2hiperc-wrapper [options] [ps-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>foo2hiperc-wrapper</b> is a Foomatic compatible printer wrapper for the <b>foo2hiperc</b> printer driver. This script reads a Postscript <i>ps-file</i> or standard input and converts it to the Oki HIPERC printer format for driving the Oki C310dn, C3100, C3200, C3300n, C3400n, C5100n, C5500n, C5600n and the C5800n HIPERC printers.</p>
<p>This script can be used in a standalone fashion, but is intended to be called from a printer spooler system which uses the Foomatic printer database.</p>
 <h2>COMMAND LINE OPTIONS</h2> <h3>Normal Options</h3>
<p>These are the options used to select the parameters of a print job that are usually controlled on a per job basis.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Print in color (else monochrome).</dd> 
<dt><b>-C </b><i>colormode</i></dt> 
<dd>Color correction mode [0]. <table> <tr> <td style="text-align: right;">10</td> <td>ICM color profile (using -G *.icm file)</td> </tr> </table> </dd> 
<dt><b>-d </b><i>duplex</i></dt> 
<dd>Duplex code to send to printer [1]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">off</td> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">long edge</td> <td style="text-align: right;">3</td> <td>short edge</td> </tr> </table> </dd> 
<dt><b>-m </b><i>media</i></dt> 
<dd>Media code to send to printer [0]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td>HIPERC</td> </tr> <tr> <td>plain</td> <td style="text-align: right;">0</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">1</td> </tr> <tr> <td>transparency</td> <td style="text-align: right;">2</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper size code to send to printer [2]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">A4</td> <td style="text-align: right;">2</td> <td>letter</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">3</td> <td style="border-right-style: solid;">legal</td> <td style="text-align: right;">-</td> <td>-</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">5</td> <td style="border-right-style: solid;">A5</td> <td style="text-align: right;">6</td> <td>B5jis</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">7</td> <td style="border-right-style: solid;">A6</td> <td style="text-align: right;">8</td> <td>env Monarch</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">9</td> <td style="border-right-style: solid;">env DL</td> <td style="text-align: right;">10</td> <td>env C5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">11</td> <td style="border-right-style: solid;">env #10</td> <td style="text-align: right;">12</td> <td>executive</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">13</td> <td style="border-right-style: solid;">env #9</td> <td style="text-align: right;">14</td> <td>legal 13.5&quot;</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">15</td> <td style="border-right-style: solid;">A3</td> <td style="text-align: right;">16</td> <td>tabloid/ledger</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [600x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (Input Slot) code to send to printer [0]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">0</td> <td style="border-right-style: solid;">auto select</td> <td style="text-align: right;"></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">tray1</td> <td style="text-align: right;">2</td> <td>tray2</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">3</td> <td style="border-right-style: solid;">multi</td> <td style="text-align: right;">4</td> <td>manual</td> </tr> </table> </dd> 
<dt><b>-t</b></dt> 
<dd>Draft mode. Every other pixel is white.</dd> 
<dt><b>-2 -3 -4 -5 -6 -8 -9 -10 -12 -14 -15 -16 -18</b></dt> 
<dd>Print in N-up. Requires the <b>psutils</b> package.</dd> 
<dt><b>-o </b><i>orient</i></dt> 
<dd>Orientation used for N-up. <table> <tr> <td>Portrait</td> <td>-op</td> <td>(normal)</td> </tr> <tr> <td>Landscape</td> <td>-ol</td> <td>(rotated 90 degrees anticlockwise)</td> </tr> <tr> <td>Seascape</td> <td>-os</td> <td>(rotated 90 degrees clockwise)</td> </tr> </table> </dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2hiperc</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [varies with paper size].</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [varies with paper size].</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send the logical clipping values from -u/-l in the HIPERC stream. <b>foo2hiperc-wrapper</b> always runs Ghostscript with the ideal page dimensions, so that the scale of the image is correct, regardless whether or not the printer has unprintable regions. This option is used to move the position of the clipped image back to where it belongs on the page. The default is to send the amount which was clipped by -u and -l, and should be good in most cases. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd> 
<dt><b>-z </b><i>model</i></dt> 
<dd>Model is 0 for non-A3 sized printers, and 1 for A3/Tabloid/Ledger sized printers (i.e. C810, etc.). The default is 0.</dd> 
<dt><b>-Z </b><i>compressed</i></dt> 
<dd>Use uncompressed (0) or compressed (1) JBIG data.</dd>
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
<p>These options are used for debugging <b>foo2hiperc</b> and its wrapper.</p>
<dl> 
<dt><b>-S </b><i>plane</i></dt> 
<dd>Output just a single color plane from a color print and print it on the black plane. The default is to output all color planes. <table> <tr> <td>1</td> <td>Cyan</td> </tr> <tr> <td>2</td> <td>Magenta</td> </tr> <tr> <td>3</td> <td>Yellow</td> </tr> <tr> <td>4</td> <td>Black</td> </tr> </table> </dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a monochrome HIPERC stream from a Postscript document, examine it, and then print it using <a href="/docs/linux/man/1-nc/">nc</a>(1) or <a href="/docs/linux/man/1-netcat/">netcat</a>(1):</p>
 <pre>foo2hiperc-wrapper testpage.ps &gt; testpage.hc
hipercdecode &lt; testpage.hc
nc 192.168.1.NNN 9100 &lt; testpage.hc</pre> <p>Create a color HIPERC stream from a Postscript document:</p>
 <pre>foo2hiperc-wrapper -c testpage.ps &gt; testpage.hc</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2hiperc-wrapper</b></p> <h2>SEE ALSO</h2>
<p><b>foo2hiperc</b>(1), <b>hipercdecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2hiperc.rkkda.com/</p>
