---
title: "foo2lava(1)"
name: "foo2lava"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2lava/"
description: "foo2lava – Convert Ghostscript pbmraw or bitcmyk format into a LAVAFLOW or a OPL printer stream"
---

<p>foo2lava – Convert Ghostscript pbmraw or bitcmyk format into a LAVAFLOW or a OPL printer stream</p> <h2>SYNOPSIS</h2>
<p>foo2lava [options] &lt;pbmraw-file &gt;lava-file</p><p>foo2lava [options] &lt;bitcmyk-file &gt;lava-file</p><p>foo2lava [options] &lt;pksmraw-file &gt;lava-file</p><h2>DESCRIPTION</h2>
<p><b>foo2lava</b> converts Ghostscript pbmraw, bitcmyk, or pksmraw output formats to monochrome or color LAVAFLOW or OPL streams, for driving the Konica Minolta magicolor 2530 DL network color laser printer, the Konica Minolta magicolor 2480/2480 MF AIO printer, and other Zenographics-based LAVAFLOW printers.</p>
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
<dd>Media code to send to printer [0]. <table style="border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td>Media</td> <td>2530DL</td> </tr> <tr> <td>plain</td> <td style="text-align: right;">0</td> </tr> <tr> <td>transparency</td> <td style="text-align: right;">4</td> </tr> <tr> <td>thick stock</td> <td style="text-align: right;">20</td> </tr> <tr> <td>envelope</td> <td style="text-align: right;">22</td> </tr> <tr> <td>letterhead</td> <td style="text-align: right;">23</td> </tr> <tr> <td>postcard</td> <td style="text-align: right;">25</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">26</td> </tr> <tr> <td>recycled</td> <td style="text-align: right;">27</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper code to send to printer [2]. <table style="border-style: solid;"> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">executive</td> <td style="text-align: right;">25</td> <td>A5</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">letter</td> <td style="text-align: right;">26</td> <td>A4</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">3</td> <td style="border-right-style: solid;">legal</td> <td style="text-align: right;">45</td> <td>B5jis</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">80</td> <td style="border-right-style: solid;">env Monarch</td> <td style="text-align: right;">65</td> <td>B5iso</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">81</td> <td style="border-right-style: solid;">env #10</td> <td style="text-align: right;">90</td> <td>env DL</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">91</td> <td style="border-right-style: solid;">env C5</td> <td style="text-align: right;">92</td> <td>env C6</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">835</td> <td style="border-right-style: solid;">4x6&quot; photo</td> <td style="text-align: right;">837</td> <td>10x15cm photo</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [1200x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (InputSlot) code to send to printer [255]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">Tray 1</td> <td style="text-align: right;">255</td> <td>auto</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">4</td> <td style="border-right-style: solid;">Tray 2</td> </tr> </table> </dd> 
<dt><b>-t</b></dt> 
<dd>Draft mode. Every other pixel is white.</dd> 
<dt><b>-J </b><i>filename</i></dt> 
<dd>Filename string to send to printer.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Username string to send to printer.</dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2lava</b> for a particular printer.</p>
<dl> 
<dt><b>-u </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the start of the printable region from the upper left corner, in pixels [0x0].</dd> 
<dt><b>-l </b><i>xoff</i><b>x</b><i>yoff</i></dt> 
<dd>Set the offset of the end of the printable region from the lower right corner, in pixels [0x0].</dd> 
<dt><b>-L </b><i>mask</i></dt> 
<dd>Send logical clipping amounts implied by -u/-l in the LAVAFLOW stream [3]. <table> <tr> <td>0</td> <td>don't send any logical clipping amounts</td> </tr> <tr> <td>1</td> <td>only send Y clipping amount</td> </tr> <tr> <td>2</td> <td>only send X clipping amount</td> </tr> <tr> <td>3</td> <td>send both X and Y clipping amounts</td> </tr> </table> </dd> 
<dt><b>-A</b></dt> 
<dd>AllIsBlack: convert C=1,M=1,Y=1 to just K=1. Works with bitcmyk input only.</dd> 
<dt><b>-B</b></dt> 
<dd>BlackClears: K=1 forces C,M,Y to 0. Works with bitcmyk input only.</dd> 
<dt><b>-z </b><i>model</i></dt> 
<dd>Model. The default is [0]. <table> <tr> <td>model</td> <td>protocol</td> <td>Description</td> </tr> <tr> <td>0</td> <td>LAVAFLOW</td> <td>magicolor 2490 MF</td> </tr> <tr> <td>0</td> <td>LAVAFLOW</td> <td>magicolor 2530 DL</td> </tr> <tr> <td>1</td> <td>OPL</td> <td>magicolor 2480 MF</td> </tr> <tr> <td>2</td> <td>LAVAFLOW</td> <td>magicolor 1600W</td> </tr> <tr> <td>2</td> <td>LAVAFLOW</td> <td>magicolor 1680MF</td> </tr> <tr> <td>2</td> <td>LAVAFLOW</td> <td>magicolor 1690MF</td> </tr> </table> </dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2lava</b>.</p>
<dl> 
<dt><b>-S </b><i>plane</i></dt> 
<dd>Output just a single color plane from a color print and print it on the black plane. The default is to output all color planes. <table> <tr> <td>1</td> <td>Cyan</td> </tr> <tr> <td>2</td> <td>Magenta</td> </tr> <tr> <td>3</td> <td>Yellow</td> </tr> <tr> <td>4</td> <td>Black</td> </tr> </table> </dd> 
<dt><b>-D </b><i>level</i></dt> 
<dd>Set Debug level [0].  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a black and white LAVAFLOW stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -r1200x600 -sDEVICE=pbmraw  
    -sOutputFile=- - &lt; testpage.ps  
| foo2lava -r1200x600 -g10200x6600 -p1 &gt;testpage.zm</pre> <p>Create a color LAVAFLOW stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -g10200x6600 -r1200x600 -sDEVICE=bitcmyk  
    -sOutputFile=- - &lt; testpage.ps  
| foo2lava -r1200x600 -g10200x6600 -p1 &gt;testpage.zc</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2lava</b></p> <h2>SEE ALSO</h2>
<p><b>foo2lava-wrapper</b>(1), <b>lavadecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.com&gt; <br/> http://foo2zjs.rkkda.com/</p>
