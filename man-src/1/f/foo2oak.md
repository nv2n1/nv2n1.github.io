---
title: "foo2oak(1)"
name: "foo2oak"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2oak/"
description: "foo2oak – Convert Ghostscript pbmraw, pgmraw or bitcmyk format into an OAKT printer stream"
---

<p>foo2oak – Convert Ghostscript pbmraw, pgmraw or bitcmyk format into an OAKT printer stream</p> <h2>SYNOPSIS</h2>
<p>foo2oak [options] &lt;pbmraw-file &gt;OAKT-file</p><p>foo2oak [options] &lt;pgmraw-file &gt;OAKT-file</p><p>foo2oak [options] &lt;bitcmyk-file &gt;OAKT-file</p><h2>DESCRIPTION</h2>
<p><b>foo2oak</b> converts Ghostscript pbmraw or bitcmyk output formats to monochrome or color OAKT streams, for driving the HP Color LaserJet 1500 laser printer, Kyocera KM-1636/KM-2035 copiers, and other OAKT-based printers.</p>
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
<dd>Media code to send to printer [1]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td>Code</td> </tr> <tr> <td>autoselect</td> <td style="text-align: right;">0</td> </tr> <tr> <td>plain</td> <td style="text-align: right;">1</td> </tr> <tr> <td>preprinted</td> <td style="text-align: right;">2</td> </tr> <tr> <td>letterhead</td> <td style="text-align: right;">3</td> </tr> <tr> <td>transparency</td> <td style="text-align: right;">4</td> </tr> <tr> <td>prepunched</td> <td style="text-align: right;">5</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">6</td> </tr> <tr> <td>bond</td> <td style="text-align: right;">7</td> </tr> <tr> <td>recycled</td> <td style="text-align: right;">8</td> </tr> <tr> <td>color</td> <td style="text-align: right;">9</td> </tr> <tr> <td>cardstock</td> <td style="text-align: right;">10</td> </tr> <tr> <td>envelope</td> <td style="text-align: right;">11</td> </tr> <tr> <td>light</td> <td style="text-align: right;">13</td> </tr> <tr> <td>tough</td> <td style="text-align: right;">14</td> </tr> <tr> <td>vellum</td> <td style="text-align: right;">15</td> </tr> <tr> <td>rough</td> <td style="text-align: right;">16</td> </tr> <tr> <td>thick</td> <td style="text-align: right;">19</td> </tr> <tr> <td>highqual</td> <td style="text-align: right;">20</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper code to send to printer [1]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">letter</td> <td style="text-align: right;">3</td> <td>ledger</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">5</td> <td style="border-right-style: solid;">legal</td> <td style="text-align: right;">6</td> <td>statement</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">7</td> <td style="border-right-style: solid;">executive</td> <td style="text-align: right;">8</td> <td>A3</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">9</td> <td style="border-right-style: solid;">A4</td> <td style="text-align: right;">11</td> <td>A5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">12</td> <td style="border-right-style: solid;">B4</td> <td style="text-align: right;">13</td> <td>B5jis</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">14</td> <td style="border-right-style: solid;">folio</td> <td style="text-align: right;">19</td> <td>env9</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">20</td> <td style="border-right-style: solid;">env10</td> <td style="text-align: right;">27</td> <td>envDL</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">28</td> <td style="border-right-style: solid;">envC5</td> <td style="text-align: right;">30</td> <td>envC4</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">37</td> <td style="border-right-style: solid;">envMonarch</td> <td style="text-align: right;">257</td> <td>A6</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">258</td> <td style="border-right-style: solid;">B6</td> <td style="text-align: right;">259</td> <td>B5iso</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">260</td> <td style="border-right-style: solid;">env6</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [600x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (InputSlot) code to send to printer [7]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">tray1</td> <td style="text-align: right;">2</td> <td>tray2</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">4</td> <td style="border-right-style: solid;">manual</td> <td style="text-align: right;">7</td> <td>auto</td> </tr> </table> </dd> 
<dt><b>-J </b><i>filename</i></dt> 
<dd>Filename string to send to printer.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Username string to send to printer.</dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2oak</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [0x0].</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [0x0].</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send logical clipping amounts implied by -u/-l in the OAKT stream [3]. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd> 
<dt><b>-A</b></dt> 
<dd>AllIsBlack: convert C=1,M=1,Y=1 to just K=1. Works with bitcmyk input only.</dd> 
<dt><b>-B</b></dt> 
<dd>BlackClears: K=1 forces C,M,Y to 0. Works with bitcmyk input only.</dd> 
<dt><b>-M </b><i>mirror</i></dt> 
<dd>Mirror bytes. Mirror is 0 for Kyocera KM-1635/KM-2035 and 1 for the HP Color LaserJet 1500. The default is 1.</dd> 
<dt><b>-z </b><i>model</i></dt> 
<dd>Model is 0 for the HP Color LaserJet 1500, and 1 for the Kyocera KM-1635/KM-2035 copiers. The default is 0.</dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2oak</b>.</p>
<dl> 
<dt><b>-S </b><i>plane</i></dt> 
<dd>Output just a single color plane from a color print and print it on the black plane. The default is to output all color planes. <table> <tr> <td>1</td> <td>Cyan</td> </tr> <tr> <td>2</td> <td>Magenta</td> </tr> <tr> <td>3</td> <td>Yellow</td> </tr> <tr> <td>4</td> <td>Black</td> </tr> </table> </dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a black and white OAKT stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -r600x600 -sDEVICE=pbmraw  
    -sOutputFile=- - &lt; testpage.ps  
| foo2oak -r600x600 -g5100x6600 -p1 &gt;testpage.oak</pre> <p>Create a color OAKT stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -g5100x6600 -r600x600 -sDEVICE=bitcmyk  
    -sOutputFile=- - &lt; testpage.ps  
| foo2oak -r600x600 -g5100x6600 -p1 &gt;testpage.oak</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2oak</b></p> <h2>SEE ALSO</h2>
<p><b>foo2oak-wrapper</b>(1), <b>oakdecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2oak.rkkda.com/</p>
