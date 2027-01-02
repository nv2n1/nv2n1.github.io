---
title: "foo2ddst-wrapper(1)"
name: "foo2ddst-wrapper"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2ddst-wrapper/"
description: "foo2ddst-wrapper – Convert Postscript into a DDST printer stream"
---

<p>foo2ddst-wrapper – Convert Postscript into a DDST printer stream</p> <h2>SYNOPSIS</h2>
<pre><code>foo2ddst-wrapper [options] [ps-file]</code></pre><h2>DESCRIPTION</h2>
<p><b>foo2ddst-wrapper</b> is a Foomatic compatible printer wrapper for the <b>foo2ddst</b> printer driver. This script reads a Postscript <i>ps-file</i> or standard input and converts it to DDST printer format for driving the Ricoh Aficio SP 112, the Ricoh Aficio SP 201, and other DDST-based printers.</p>
<p>This script can be used in a standalone fashion, but is intended to be called from a printer spooler system which uses the Foomatic printer database.</p>
 <h2>COMMAND LINE OPTIONS</h2> <h3>Normal Options</h3>
<p>These are the options used to select the parameters of a print job that are usually controlled on a per job basis.</p>
<dl> 
<dt><b>-d </b><i>duplex</i></dt> 
<dd>Duplex code to send to printer [1]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">off</td> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">long edge</td> <td style="text-align: right;">3</td> <td>short edge</td> </tr> </table> </dd> 
<dt><b>-m </b><i>media</i></dt> 
<dd>Media code to send to printer [1]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td>Code</td> </tr> <tr> <td>plain&amp;recycled 1</td> </tr> <tr> <td>paper 2</td> </tr> <tr> <td>thin 3</td> </tr> <tr> <td>thick 4</td> </tr> <tr> <td>recycled 5</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper size code to send to printer [1]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">letter</td> <td style="text-align: right;">5</td> <td>A4</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">legal</td> <td style="text-align: right;">6</td> <td>A5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">3</td> <td style="border-right-style: solid;">executive</td> <td style="text-align: right;">7</td> <td>A6</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">4</td> <td style="border-right-style: solid;">invoice(5.5x8.5)</td> <td style="text-align: right;">8</td> <td>B5 JIS</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;"></td> <td style="border-right-style: solid;"></td> <td style="text-align: right;">10</td> <td>16k 197x273</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">11</td> <td style="border-right-style: solid;">16k 184x260</td> <td style="text-align: right;">12</td> <td>16k 195x270</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [600x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (Input Slot) code to send to printer [7]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">upper</td> <td style="text-align: right;">2</td> <td>manual</td> </tr> </table> </dd> 
<dt><b>-t</b></dt> 
<dd>Draft mode. Every other pixel is white.</dd> 
<dt><b>-T </b><i>density</i></dt> 
<dd>Print density (1-5). The default is 3 (medium).</dd> 
<dt><b>-2 -3 -4 -5 -6 -8 -9 -10 -12 -14 -15 -16 -18</b></dt> 
<dd>Print in N-up. Requires the <b>psutils</b> package.</dd> 
<dt><b>-o </b><i>orient</i></dt> 
<dd>Orientation used for N-up. <table> <tr> <td>Portrait</td> <td>-op</td> <td>(normal)</td> </tr> <tr> <td>Landscape</td> <td>-ol</td> <td>(rotated 90 degrees anticlockwise)</td> </tr> <tr> <td>Seascape</td> <td>-os</td> <td>(rotated 90 degrees clockwise)</td> </tr> </table> </dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2ddst</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [varies with paper size]. The defaults should work on the 2200DL and 2300DL, and have not been tested on any other printers.</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [varies with paper size]. The defaults should work on the 2200DL and 2300DL, and have not been tested on any other printers.</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send the logical clipping values from -u/-l in the ZjStream. <b>foo2ddst-wrapper</b> always runs Ghostscript with the ideal page dimensions, so that the scale of the image is correct, regardless whether or not the printer has unprintable regions. This option is used to move the position of the clipped image back to where it belongs on the page. The default is to send the amount which was clipped by -u and -l, and should be good in most cases. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2ddst</b> and its wrapper.</p>
<dl> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a monochrome ZjStream from a Postscript document, examine it, and then print it using a RAW print queue:</p>
 <pre>foo2ddst-wrapper testpage.ps &gt; testpage.ddst
ddstdecode &lt; testpage.ddst
lpr -P raw testpage.ddst</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2ddst-wrapper</b></p> <h2>SEE ALSO</h2>
<p><b>foo2ddst</b>(1), <b>ddstdecode</b>(1) <br/> <b>https://github.com/madlynx/ricoh-sp100</b></p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2ddst.rkkda.com/</p>
