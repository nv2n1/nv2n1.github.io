---
title: "foo2slx(1)"
name: "foo2slx"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2slx/"
description: "foo2slx – Convert Ghostscript pbmraw or bitcmyk format into a SLX printer stream"
---

<p>foo2slx – Convert Ghostscript pbmraw or bitcmyk format into a SLX printer stream</p> <h2>SYNOPSIS</h2>
<p>foo2slx [options] &lt;pbmraw-file &gt;slx-file</p><p>foo2slx [options] &lt;bitcmyk-file &gt;slx-file</p><p>foo2slx [options] &lt;pksmraw-file &gt;slx-file</p><h2>DESCRIPTION</h2>
<p><b>foo2slx</b> converts Ghostscript pbmraw, bitcmyk, or pksmraw output formats to monochrome or color SLX streams, for driving the Lexmark C500 network color laser printer and other SLZ-based printers. The SLX stream is a variant of ZjStream produced by Software Imaging K.K.</p>
 <h2>COMMAND LINE OPTIONS</h2> <h3>Normal Options</h3>
<p>These are the options used to select the parameters of a print job that are usually controlled on a per job basis.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Force color mode if autodetect doesn't work.</dd> 
<dt><b>-g </b><i>xpix</i><b>x</b><i>ypix</i></dt> 
<dd>Set page dimensions in pixels [10200x6600].</dd> 
<dt><b>-m </b><i>media</i></dt> 
<dd>Media code to send to printer [0]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td>SLX</td> </tr> <tr> <td>plain</td> <td style="text-align: right;">0</td> </tr> <tr> <td>transparency</td> <td style="text-align: right;">1</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">2</td> </tr> <tr> <td>thick1</td> <td style="text-align: right;">3</td> </tr> <tr> <td>envelope1</td> <td style="text-align: right;">4</td> </tr> <tr> <td>thin</td> <td style="text-align: right;">5</td> </tr> <tr> <td>thick2</td> <td style="text-align: right;">6</td> </tr> <tr> <td>envelope2</td> <td style="text-align: right;">7</td> </tr> <tr> <td>middle</td> <td style="text-align: right;">8</td> </tr> <tr> <td>special</td> <td style="text-align: right;">9</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper code to send to printer [6]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">6</td> <td style="border-right-style: solid;">letter</td> <td style="text-align: right;">2</td> <td>A4</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">9</td> <td style="border-right-style: solid;">legal</td> <td style="text-align: right;">4</td> <td>B5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">8</td> <td style="border-right-style: solid;">executive</td> <td style="text-align: right;">5</td> <td>B5iso</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">10</td> <td style="border-right-style: solid;">env #10</td> <td style="text-align: right;">11</td> <td>env DL</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [1200x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (InputSlot) code to send to printer [0]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">0</td> <td style="border-right-style: solid;">auto</td> <td style="text-align: right;">1</td> <td>cassette1</td> </tr> </table> </dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2slx</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [0x0].</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [0x0].</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send logical clipping amounts implied by -u/-l in the ZjStream [3]. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd> 
<dt><b>-A</b></dt> 
<dd>AllIsBlack: convert C=1,M=1,Y=1 to just K=1. Works with bitcmyk input only.</dd> 
<dt><b>-B</b></dt> 
<dd>BlackClears: K=1 forces C,M,Y to 0. Works with bitcmyk input only.</dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2slx</b>.</p>
<dl> 
<dt><b>-S </b><i>plane</i></dt> 
<dd>Output just a single color plane from a color print and print it on the black plane. The default is to output all color planes. <table> <tr> <td>1</td> <td>Cyan</td> </tr> <tr> <td>2</td> <td>Magenta</td> </tr> <tr> <td>3</td> <td>Yellow</td> </tr> <tr> <td>4</td> <td>Black</td> </tr> </table> </dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a black and white SLX stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -r1200x600 -sDEVICE=pbmraw  
    -sOutputFile=- - &lt; testpage.ps  
| foo2slx -r1200x600 -g10200x6600 -p1 &gt;testpage.zm</pre> <p>Create a color SLX stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -g10200x6600 -r1200x600 -sDEVICE=bitcmyk  
    -sOutputFile=- - &lt; testpage.ps  
| foo2slx -r1200x600 -g10200x6600 -p1 &gt;testpage.zc</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2slx</b></p> <h2>SEE ALSO</h2>
<p><b>foo2slx-wrapper</b>(1), <b>slxdecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2slx.rkkda.com/</p>
