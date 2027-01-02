---
title: "foo2hbpl2(1)"
name: "foo2hbpl2"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2hbpl2/"
description: "foo2hbpl2 – Convert Ghostscript pbmraw or bitcmyk format into a ZJS printer stream"
---

<p>foo2hbpl2 – Convert Ghostscript pbmraw or bitcmyk format into a ZJS printer stream</p> <h2>SYNOPSIS</h2>
<p>foo2hbpl2 [options] &lt;pbmraw-file &gt;hbpl2-file</p><p>foo2hbpl2 [options] &lt;bitcmyk-file &gt;hbpl2-file</p><p>foo2hbpl2 [options] &lt;pksmraw-file &gt;hbpl2-file</p><h2>DESCRIPTION</h2>
<p><b>foo2hbpl2</b> converts Ghostscript pbmraw, bitcmyk, or pksmraw output formats to monochrome or color HBPL version 2 streams, for driving the Dell 1355, Dell C1765, Epson AcuLaser M1400, Epson AcuLaser CX17NF, Fuji Xerox DocuPrint CM205, Fuji Xerox DocuPrint CM215, Fuji Xerox DocuPrint M215, Fuji Xerox DocuPrint P205, Xerox Phaser 3010, Xerox Phaser 3040, Xerox WorkCentre 3045 MFP, and Xerox WorkCentre 6015 MFP printers.</p>
 <h2>COMMAND LINE OPTIONS</h2> <h3>Normal Options</h3>
<p>These are the options used to select the parameters of a print job that are usually controlled on a per job basis.</p>
<dl> 
<dt><b>-c</b></dt> 
<dd>Force color mode if autodetect doesn't work.</dd> 
<dt><b>-d </b><i>duplex</i></dt> 
<dd>Duplex code to send to printer [1]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">off</td> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">long edge</td> <td style="text-align: right;">3</td> <td>short edge</td> </tr> </table> </dd> 
<dt><b>-g </b><i>xpix</i><b>x</b><i>ypix</i></dt> 
<dd>Set page dimensions in pixels [10200x6600].</dd> 
<dt><b>-m </b><i>media</i></dt> 
<dd>Media code to send to printer [1]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td style="text-align: right;">HBPL</td> </tr> <tr> <td>plain</td> <td style="text-align: right;">1</td> </tr> <tr> <td>bond</td> <td style="text-align: right;">2</td> </tr> <tr> <td>lwcard</td> <td style="text-align: right;">3</td> </tr> <tr> <td>lwgcard</td> <td style="text-align: right;">4</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">5</td> </tr> <tr> <td>envelope</td> <td style="text-align: right;">6</td> </tr> <tr> <td>recycled</td> <td style="text-align: right;">7</td> </tr> <tr> <td>plain2</td> <td style="text-align: right;">8</td> </tr> <tr> <td>bond2</td> <td style="text-align: right;">9</td> </tr> <tr> <td>lwcard2</td> <td style="text-align: right;">10</td> </tr> <tr> <td>lwgcard2</td> <td style="text-align: right;">11</td> </tr> <tr> <td>recycled2</td> <td style="text-align: right;">12</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper code to send to printer [1]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Paper</td> <td style="text-align: right;">HBPL</td> </tr> <tr> <td>A4</td> <td style="text-align: right;">1</td> </tr> <tr> <td>B5jis</td> <td style="text-align: right;">2</td> </tr> <tr> <td>A5</td> <td style="text-align: right;">3</td> </tr> <tr> <td>letter</td> <td style="text-align: right;">4</td> </tr> <tr> <td>executive</td> <td style="text-align: right;">5</td> </tr> <tr> <td>fanfold german legal</td> <td style="text-align: right;">6</td> </tr> <tr> <td>folio</td> <td style="text-align: right;">6</td> </tr> <tr> <td>legal</td> <td style="text-align: right;">7</td> </tr> <tr> <td>env#10</td> <td style="text-align: right;">9</td> </tr> <tr> <td>envMonarch</td> <td style="text-align: right;">10</td> </tr> <tr> <td>envC5</td> <td style="text-align: right;">11</td> </tr> <tr> <td>envDL</td> <td style="text-align: right;">12</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [1200x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (InputSlot) code to send to printer [7]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">upper</td> <td style="text-align: right;">4</td> <td>manual</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">lower</td> <td style="text-align: right;">7</td> <td>auto</td> </tr> </table> </dd> 
<dt><b>-t</b></dt> 
<dd>Draft mode. Every other pixel is white.</dd> 
<dt><b>-J </b><i>filename</i></dt> 
<dd>Filename string to send to printer.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Username string to send to printer.</dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2hbpl2</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [0x0].</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [0x0].</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send logical clipping amounts implied by -u/-l in the ZjStream [3]. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd> 
<dt><b>-P</b></dt> 
<dd>Do not send START_PLANE codes on monochrome output. May be needed by some black and white only printers, such as the HP LaserJet 1000.</dd> 
<dt><b>-A</b></dt> 
<dd>AllIsBlack: convert C=1,M=1,Y=1 to just K=1. Works with bitcmyk input only.</dd> 
<dt><b>-B</b></dt> 
<dd>BlackClears: K=1 forces C,M,Y to 0. Works with bitcmyk input only.</dd> 
<dt><b>-X </b><i>padlen</i></dt> 
<dd>Add extra zero padding to the end of BID segments. The default is 16 bytes. Padding 16 bytes of zeroes is needed for older ZjStream printers, such as the Minolta 2200DL and HP LaserJet 1000, and seems harmless to newer ones, such as the Minolta 2300DL. So the default should be good for all cases.</dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2hbpl2</b>.</p>
<dl> 
<dt><b>-S </b><i>plane</i></dt> 
<dd>Output just a single color plane from a color print and print it on the black plane. The default is to output all color planes. <table> <tr> <td>1</td> <td>Cyan</td> </tr> <tr> <td>2</td> <td>Magenta</td> </tr> <tr> <td>3</td> <td>Yellow</td> </tr> <tr> <td>4</td> <td>Black</td> </tr> </table> </dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a black and white ZJS stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -r1200x600 -sDEVICE=pbmraw  
    -sOutputFile=- - &lt; testpage.ps  
| foo2hbpl2 -r1200x600 -g10200x6600 -p1 &gt;testpage.zm</pre> <p>Create a color ZJS stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -g10200x6600 -r1200x600 -sDEVICE=bitcmyk  
    -sOutputFile=- - &lt; testpage.ps  
| foo2hbpl2 -r1200x600 -g10200x6600 -p1 &gt;testpage.zc</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2hbpl2</b></p> <h2>SEE ALSO</h2>
<p><b>foo2hbpl2-wrapper</b>(1), <b>hbpldecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> Peter Korf &lt;peter@niendo.de&gt; <br/> http://foo2hbpl.rkkda.com/</p>
