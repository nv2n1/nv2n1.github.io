---
title: "foo2hiperc(1)"
name: "foo2hiperc"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2hiperc/"
description: "foo2hiperc – Convert Ghostscript pbmraw or bitcmyk format into a HIPERC printer stream"
---

<p>foo2hiperc – Convert Ghostscript pbmraw or bitcmyk format into a HIPERC printer stream</p> <h2>SYNOPSIS</h2>
<p>foo2hiperc [options] &lt;pbmraw-file &gt;hiperc-file</p><p>foo2hiperc [options] &lt;bitcmyk-file &gt;hiperc-file</p><p>foo2hiperc [options] &lt;pksmraw-file &gt;hiperc-file</p><h2>DESCRIPTION</h2>
<p><b>foo2hiperc</b> converts Ghostscript pbmraw, bitcmyk, or pksmraw output formats to monochrome or color HIPERC streams, for driving the Oki C310dn, C3100, C3200, C3300n, C3400n, C5100n, C5500n, C5600n, and the C5800n HIPERC printers.</p>
 <h2>COMMAND LINE OPTIONS</h2> <h3>Normal Options</h3>
<p>These are the options used to select the parameters of a print job that are usually controlled on a per job basis.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Force color mode if autodetect doesn't work.</dd> 
<dt><b>-d </b><i>duplex</i></dt> 
<dd>Duplex code to send to printer [1]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">off</td> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">long edge</td> <td style="text-align: right;">3</td> <td>short edge</td> </tr> </table> </dd> 
<dt><b>-g </b><i>xpix</i><b>x</b><i>ypix</i></dt> 
<dd>Set page dimensions in pixels [5100x6600].</dd> 
<dt><b>-m </b><i>media</i></dt> 
<dd>Media code to send to printer [0]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td>HIPERC</td> </tr> <tr> <td>plain</td> <td style="text-align: right;">0</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">1</td> </tr> <tr> <td>transparency</td> <td style="text-align: right;">2</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper code to send to printer [2]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">A4</td> <td style="text-align: right;">2</td> <td>letter</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">3</td> <td style="border-right-style: solid;">legal</td> <td style="text-align: right;">-</td> <td>-</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">5</td> <td style="border-right-style: solid;">A5</td> <td style="text-align: right;">6</td> <td>B5jis</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">7</td> <td style="border-right-style: solid;">A6</td> <td style="text-align: right;">8</td> <td>env Monarch</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">9</td> <td style="border-right-style: solid;">env DL</td> <td style="text-align: right;">10</td> <td>env C5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">11</td> <td style="border-right-style: solid;">env #10</td> <td style="text-align: right;">12</td> <td>executive</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">13</td> <td style="border-right-style: solid;">env #9</td> <td style="text-align: right;">14</td> <td>legal 13.5&quot;</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">15</td> <td style="border-right-style: solid;">A3</td> <td style="text-align: right;">16</td> <td>tabloid/ledger</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [600x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (InputSlot) code to send to printer [0]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">0</td> <td style="border-right-style: solid;">auto select</td> <td style="text-align: right;"></td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">tray1</td> <td style="text-align: right;">2</td> <td>tray2</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">3</td> <td style="border-right-style: solid;">multi</td> <td style="text-align: right;">4</td> <td>manual</td> </tr> </table> </dd> 
<dt><b>-t</b></dt> 
<dd>Draft mode. Every other pixel is white.</dd> 
<dt><b>-J </b><i>filename</i></dt> 
<dd>Filename string to send to printer.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Username string to send to printer.</dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2hiperc</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [0x0].</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [0x0].</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send logical clipping amounts implied by -u/-l in the HIPERC stream [3]. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd> 
<dt><b>-A</b></dt> 
<dd>AllIsBlack: convert C=1,M=1,Y=1 to just K=1. Works with bitcmyk input only.</dd> 
<dt><b>-B</b></dt> 
<dd>BlackClears: K=1 forces C,M,Y to 0. Works with bitcmyk input only.</dd> 
<dt><b>-Z </b><i>compressed</i></dt> 
<dd>Use uncompressed (0) or compressed (1) JBIG data.</dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2hiperc</b>.</p>
<dl> 
<dt><b>-S </b><i>plane</i></dt> 
<dd>Output just a single color plane from a color print and print it on the black plane. The default is to output all color planes. <table> <tr> <td>1</td> <td>Cyan</td> </tr> <tr> <td>2</td> <td>Magenta</td> </tr> <tr> <td>3</td> <td>Yellow</td> </tr> <tr> <td>4</td> <td>Black</td> </tr> </table> </dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a black and white HIPERC stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -r600x600 -sDEVICE=pbmraw  
    -sOutputFile=- - &lt; testpage.ps  
| foo2hiperc -r600x600 -g5100x6600 -p0 &gt;testpage.zm</pre> <p>Create a color HIPERC stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -g5100x6600 -r600x600 -sDEVICE=bitcmyk  
    -sOutputFile=- - &lt; testpage.ps  
| foo2hiperc -r600x600 -g5100x6600 -p0 &gt;testpage.zc</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2hiperc</b></p> <h2>SEE ALSO</h2>
<p><b>foo2hiperc-wrapper</b>(1), <b>hipercdecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.com&gt; <br/> http://foo2hiperc.rkkda.com/</p>
