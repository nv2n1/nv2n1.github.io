---
title: "foo2hp2600-wrapper(1)"
name: "foo2hp2600-wrapper"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2hp2600-wrapper/"
description: "foo2hp2600-wrapper – Convert Postscript into a ZJS printer stream"
---

<p>foo2hp2600-wrapper – Convert Postscript into a ZJS printer stream</p> <h2>SYNOPSIS</h2>
<pre><code>foo2hp2600-wrapper [options] [ps-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>foo2hp2600-wrapper</b> is a Foomatic compatible printer wrapper for the <b>foo2hp</b> printer driver. This script reads a Postscript <i>ps-file</i> or standard input and converts it to Zenographics ZjStream printer format for driving the Hewlett-Packard 2600n color laser printer and other Zenographics-based printers.</p>
<p>This script can be used in a standalone fashion, but is intended to be called from a printer spooler system which uses the Foomatic printer database.</p>
 <h2>COMMAND LINE OPTIONS</h2> <h3>Normal Options</h3>
<p>These are the options used to select the parameters of a print job that are usually controlled on a per job basis.</p>
<dl> 
<dt><b>-b </b><i>bits</i></dt> 
<dd>Number of bits per plane. 1 or 2. [1].</dd> 
<dt><b>-c</b></dt> 
<dd>Print in color (else monochrome).</dd> 
<dt><b>-d </b><i>duplex</i></dt> 
<dd>Duplex code to send to printer [1]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">off</td> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">long edge</td> <td style="text-align: right;">3</td> <td>short edge</td> </tr> </table> </dd> 
<dt><b>-m </b><i>media</i></dt> 
<dd>Media code to send to printer [1]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td>HPLJ 2600n</td> </tr> <tr> <td>plain</td> <td style="text-align: right;">1</td> </tr> <tr> <td>preprinted</td> <td style="text-align: right;">514</td> </tr> <tr> <td>letterhead</td> <td style="text-align: right;">513</td> </tr> <tr> <td>transparency</td> <td style="text-align: right;">2</td> </tr> <tr> <td>prepunched</td> <td style="text-align: right;">515</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">265</td> </tr> <tr> <td>bond</td> <td style="text-align: right;">260</td> </tr> <tr> <td>recycled</td> <td style="text-align: right;">516</td> </tr> <tr> <td>color</td> <td style="text-align: right;">512</td> </tr> <tr> <td>tough</td> <td style="text-align: right;">276</td> </tr> <tr> <td>envelope</td> <td style="text-align: right;">267</td> </tr> <tr> <td>light</td> <td style="text-align: right;">258</td> </tr> <tr> <td>heavy</td> <td style="text-align: right;">262</td> </tr> <tr> <td>cardstock</td> <td style="text-align: right;">261</td> </tr> <tr> <td>lightglossy</td> <td style="text-align: right;">268</td> </tr> <tr> <td>glossy</td> <td style="text-align: right;">269</td> </tr> <tr> <td>heavyglossy</td> <td style="text-align: right;">270</td> </tr> <tr> <td>cover</td> <td style="text-align: right;">277</td> </tr> <tr> <td>photo</td> <td style="text-align: right;">278</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper size code to send to printer [1]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">letter</td> <td style="text-align: right;">9</td> <td>A4</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">5</td> <td style="border-right-style: solid;">legal</td> <td style="text-align: right;">11</td> <td>A5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">7</td> <td style="border-right-style: solid;">executive</td> <td style="text-align: right;">13</td> <td>B5jis</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">20</td> <td style="border-right-style: solid;">env #10</td> <td style="text-align: right;">27</td> <td>env DL</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">28</td> <td style="border-right-style: solid;">env C5</td> <td style="text-align: right;">34</td> <td>env B5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">37</td> <td style="border-right-style: solid;">env Monarch</td> <td style="text-align: right;"></td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [1200x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (Input Slot) code to send to printer [7]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">tray 2</td> <td style="text-align: right;">4</td> <td>manual/tray 1</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">tray 3</td> <td style="text-align: right;">7</td> <td>auto</td> </tr> </table> </dd> 
<dt><b>-t</b></dt> 
<dd>Draft mode. Every other pixel is white.</dd> 
<dt><b>-2 -3 -4 -5 -6 -8 -9 -10 -12 -14 -15 -16 -18</b></dt> 
<dd>Print in N-up. Requires the <b>psutils</b> package.</dd> 
<dt><b>-o </b><i>orient</i></dt> 
<dd>Orientation used for N-up. <table> <tr> <td>Portrait</td> <td>-op</td> <td>(normal)</td> </tr> <tr> <td>Landscape</td> <td>-ol</td> <td>(rotated 90 degrees anticlockwise)</td> </tr> <tr> <td>Seascape</td> <td>-os</td> <td>(rotated 90 degrees clockwise)</td> </tr> </table> </dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2hp</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [varies with paper size]. The defaults should work on the 2200DL and 2300DL, and have not been tested on any other printers.</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [varies with paper size]. The defaults should work on the 2200DL and 2300DL, and have not been tested on any other printers.</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send the logical clipping values from -u/-l in the ZjStream. <b>foo2hp2600-wrapper</b> always runs Ghostscript with the ideal page dimensions, so that the scale of the image is correct, regardless whether or not the printer has unprintable regions. This option is used to move the position of the clipped image back to where it belongs on the page. The default is to send the amount which was clipped by -u and -l, and should be good in most cases. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd> 
<dt><b>-O </b><i>parm=val</i></dt> 
<dd>Alignment of CMYK. <i>parm</i> is c, m, y, or k. <i>val</i> is in rows. Multiple options are allowed. The default is &quot;-Oc=0 -Om=0 -Oy=0 -Ok=0&quot;.</dd> 
<dt><b>-P</b></dt> 
<dd>Do not send START_PLANE codes on monochrome output. May be needed by some monochrome-only printers, such as the HP LaserJet 1000.</dd> 
<dt><b>-X </b><i>padlen</i></dt> 
<dd>Add extra zero padding to the end of BID segments. The default is 16 bytes. Padding 16 bytes of zeroes is needed for older ZjStream printers, such as the Minolta 2200DL and HP LaserJet 1000, and seems harmless to newer ones, such as the Minolta 2300DL. So the default should be good for all cases.</dd> 
<dt><b>-z </b><i>model</i></dt> 
<dd>Model: Model: 0=HP CLJ 1600/2600n; 1=HP CLJ CP1215</dd>
</dl> <h3>Color Tweaking Options</h3>
<p>These are the options used to control the quality of color output. Color correction is currently a WORK IN PROGRESS.</p>
<dl> 
<dt><b>-g </b><i>gsopts</i></dt> 
<dd>Additional options to pass to Ghostscript, such as -g“-dDITHERPPI=nnn”, etc. This option may appear more than once.</dd> 
<dt><b>-G </b><i>profile.icm</i></dt> 
<dd>Convert <i>profile.icm</i> to a Postscript color rendering dictionary (CRD) using <b>foo2zjs-icc2ps</b> and adjust the printer colors by using the Postscript <b>setcolorrendering</b> operator. If <i>profile.icm</i> is none.icm, then prepare for ordering a ICM custom printer profile (i.e. from www.ICCFactory.com).</dd> 
<dt><b>-G </b><i>gamma-file.ps</i></dt> 
<dd>Prepend <i>gamma-file.ps</i> to the Postscript input to perform color correction using the <b>setcolortransfer</b> Postscript operator. For example, the file might contain: <br/> {0.333 exp} {0.333 exp} {0.333 exp} {0.333 exp} setcolortransfer</dd> 
<dt><b>-I </b><i>intent</i></dt> 
<dd>Select profile intent from the ICM file. 0=Perceptual, 1=Colorimetric, 2=Saturation, 3=Absolute. Default is 0 (perceptual).</dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2hp</b> and its wrapper.</p>
<dl> 
<dt><b>-S </b><i>plane</i></dt> 
<dd>Output just a single color plane from a color print and print it on the black plane. The default is to output all color planes. <table> <tr> <td>1</td> <td>Cyan</td> </tr> <tr> <td>2</td> <td>Magenta</td> </tr> <tr> <td>3</td> <td>Yellow</td> </tr> <tr> <td>4</td> <td>Black</td> </tr> </table> </dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a monochrome ZjStream from a Postscript document, examine it, and then print it using a RAW print queue:</p>
 <pre>foo2hp2600-wrapper testpage.ps &gt; testpage.zm
zjsdecode &lt; testpage.zm
lpr -P raw testpage.zm</pre> <p>Create a color ZjStream stream from a Postscript document:</p>
 <pre>foo2hp2600-wrapper -c testpage.ps &gt; testpage.zc</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2hp2600-wrapper</b></p> <h2>SEE ALSO</h2>
<p><b>foo2hp</b>(1), <b>zjsdecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2hp.rkkda.com/</p>
