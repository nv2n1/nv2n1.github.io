---
title: "foo2zjs(1)"
name: "foo2zjs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-foo2zjs/"
description: "foo2zjs – Convert Ghostscript pbmraw or bitcmyk format into a ZJS printer stream"
---

<p>foo2zjs – Convert Ghostscript pbmraw or bitcmyk format into a ZJS printer stream</p> <h2>SYNOPSIS</h2>
<p>foo2zjs [options] &lt;pbmraw-file &gt;zjs-file</p><p>foo2zjs [options] &lt;bitcmyk-file &gt;zjs-file</p><p>foo2zjs [options] &lt;pksmraw-file &gt;zjs-file</p><h2>DESCRIPTION</h2>
<p><b>foo2zjs</b> converts Ghostscript pbmraw, bitcmyk, or pksmraw output formats to monochrome or color ZJS streams, for driving the Minolta/QMS 2300 DL network color laser printer and other Zenographics-based printers.</p>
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
<dd>Media code to send to printer [1]. <table style="border-top-style: solid;"> <tr> <td rowspan="3">Media</td> <td style="text-align: right;">2300DL</td> <td style="text-align: right;">2200DL</td> <td style="text-align: right;">HP 1018</td> <td style="text-align: right;">HP P1102</td> <td style="text-align: right;">HP</td> </tr> <tr> <td style="text-align: right;">HP 1005</td> <td style="text-align: right;"></td> <td style="text-align: right;">HP 1020</td> <td style="text-align: right;">HP P1606</td> <td style="text-align: right;">CP1025</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">-z0</td> <td style="text-align: right;">-z0</td> <td style="text-align: right;">-z1</td> <td style="text-align: right;">-z2</td> <td style="text-align: right;">-z3</td> </tr> <tr> <td>standard</td> <td style="text-align: right;">1</td> <td style="text-align: right;">1</td> <td style="text-align: right;">1</td> <td style="text-align: right;">1</td> <td style="text-align: right;">1</td> </tr> <tr> <td>transparency</td> <td style="text-align: right;">2</td> <td style="text-align: right;">2</td> <td style="text-align: right;">2</td> <td style="text-align: right;">2</td> <td style="text-align: right;">2</td> </tr> <tr> <td>envelope</td> <td style="text-align: right;">257</td> <td style="text-align: right;">na</td> <td style="text-align: right;">267</td> <td style="text-align: right;">267</td> <td style="text-align: right;">267</td> </tr> <tr> <td>letterhead</td> <td style="text-align: right;">259</td> <td style="text-align: right;">na</td> <td style="text-align: right;">513</td> <td style="text-align: right;">513</td> <td style="text-align: right;">513</td> </tr> <tr> <td>bond</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">260</td> <td style="text-align: right;">260</td> <td style="text-align: right;">260</td> </tr> <tr> <td>thick</td> <td style="text-align: right;">261</td> <td style="text-align: right;">4</td> <td style="text-align: right;">261</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> </tr> <tr> <td>postcard</td> <td style="text-align: right;">262</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> </tr> <tr> <td>rough</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">263</td> <td style="text-align: right;">263</td> <td style="text-align: right;">263</td> </tr> <tr> <td>heavy</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">262</td> <td style="text-align: right;">262</td> <td style="text-align: right;">262</td> </tr> <tr> <td>labels</td> <td style="text-align: right;">263</td> <td style="text-align: right;">3</td> <td style="text-align: right;">263</td> <td style="text-align: right;">265</td> <td style="text-align: right;">265</td> </tr> <tr> <td>vellum</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">273</td> <td style="text-align: right;">273</td> <td style="text-align: right;">273</td> </tr> <tr> <td>medium</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">282</td> <td style="text-align: right;">282</td> </tr> <tr> <td>extraheavy</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">283</td> <td style="text-align: right;">283</td> </tr> <tr> <td>color</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">512</td> <td style="text-align: right;">512</td> <td style="text-align: right;">512</td> </tr> <tr> <td>light</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">258</td> <td style="text-align: right;">258</td> <td style="text-align: right;">258</td> </tr> <tr> <td>preprinted</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">514</td> <td style="text-align: right;">514</td> <td style="text-align: right;">514</td> </tr> <tr> <td>prepunched</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">515</td> <td style="text-align: right;">515</td> <td style="text-align: right;">515</td> </tr> <tr> <td>recycled</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">516</td> <td style="text-align: right;">516</td> <td style="text-align: right;">516</td> </tr> </table> </dd> 
<dt><b>-p </b><i>paper</i></dt> 
<dd>Paper code to send to printer [1]. <table style="border-top-style: solid;"> <tr> <td rowspan="3">Paper</td> <td style="text-align: right;">MC 2300DL</td> <td style="text-align: right;">HP 1018</td> <td style="text-align: right;">HP P1102</td> <td style="text-align: right;">HP</td> </tr> <tr> <td style="text-align: right;">HP 1005</td> <td style="text-align: right;">HP 1020</td> <td style="text-align: right;">HP P1606</td> <td style="text-align: right;">CP1025</td> </tr> <tr style="border-bottom-style: solid;"> <td style="text-align: right;">-z0</td> <td style="text-align: right;">-z1</td> <td style="text-align: right;">-z2</td> <td style="text-align: right;">-z3</td> </tr> <tr> <td>letter</td> <td style="text-align: right;">1</td> <td style="text-align: right;">1</td> <td style="text-align: right;">1</td> <td style="text-align: right;">1</td> </tr> <tr> <td>legal</td> <td style="text-align: right;">5</td> <td style="text-align: right;">5</td> <td style="text-align: right;">5</td> <td style="text-align: right;">5</td> </tr> <tr> <td>executive</td> <td style="text-align: right;">7</td> <td style="text-align: right;">7</td> <td style="text-align: right;">7</td> <td style="text-align: right;">7</td> </tr> <tr> <td>A4</td> <td style="text-align: right;">9</td> <td style="text-align: right;">9</td> <td style="text-align: right;">9</td> <td style="text-align: right;">9</td> </tr> <tr> <td>A5</td> <td style="text-align: right;">11</td> <td style="text-align: right;">11</td> <td style="text-align: right;">11</td> <td style="text-align: right;">11</td> </tr> <tr> <td>B5jis</td> <td style="text-align: right;">13</td> <td style="text-align: right;">13</td> <td style="text-align: right;">13</td> <td style="text-align: right;">13</td> </tr> <tr> <td>env #10</td> <td style="text-align: right;">20</td> <td style="text-align: right;">20</td> <td style="text-align: right;">20</td> <td style="text-align: right;">20</td> </tr> <tr> <td>env DL</td> <td style="text-align: right;">27</td> <td style="text-align: right;">27</td> <td style="text-align: right;">27</td> <td style="text-align: right;">27</td> </tr> <tr> <td>env CL</td> <td style="text-align: right;">28</td> <td style="text-align: right;">28</td> <td style="text-align: right;">28</td> <td style="text-align: right;">28</td> </tr> <tr> <td>env B5</td> <td style="text-align: right;">34</td> <td style="text-align: right;">34</td> <td style="text-align: right;">34</td> <td style="text-align: right;">34</td> </tr> <tr> <td>env Monarch</td> <td style="text-align: right;">37</td> <td style="text-align: right;">37</td> <td style="text-align: right;">37</td> <td style="text-align: right;">37</td> </tr> <tr> <td>postcard (japan)</td> <td style="text-align: right;">na</td> <td style="text-align: right;">260</td> <td style="text-align: right;">43</td> <td style="text-align: right;">43</td> </tr> <tr> <td>B5iso</td> <td style="text-align: right;">na</td> <td style="text-align: right;">259</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> </tr> <tr> <td>A6</td> <td style="text-align: right;">na</td> <td style="text-align: right;">262</td> <td style="text-align: right;">70</td> <td style="text-align: right;">70</td> </tr> <tr> <td>double postcard</td> <td rowspan="2" style="text-align: right;">na</td> <td rowspan="2" style="text-align: right;">261</td> <td rowspan="2" style="text-align: right;">82</td> <td rowspan="2" style="text-align: right;">82</td> </tr> <tr> <td> rotated</td> </tr> <tr> <td>16k 197x273</td> <td style="text-align: right;">na</td> <td style="text-align: right;">257</td> <td style="text-align: right;">257</td> <td style="text-align: right;">257</td> </tr> <tr> <td>fanfold german legal</td> <td rowspan="2" style="text-align: right;">na</td> <td rowspan="2" style="text-align: right;">258</td> <td rowspan="2" style="text-align: right;">258</td> <td rowspan="2" style="text-align: right;">258</td> </tr> <tr> <td> legal</td> </tr> <tr> <td>16k 184x260</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">263</td> <td style="text-align: right;">263</td> </tr> <tr> <td>16k 195x270</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">264</td> <td style="text-align: right;">264</td> </tr> <tr> <td>photo 4x6</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">268</td> </tr> <tr> <td>photo 5x8</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">269</td> </tr> <tr> <td>photo 10x15</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">na</td> <td style="text-align: right;">270</td> </tr> </table> </dd> 
<dt><b>-n </b><i>copies</i></dt> 
<dd>Number of copies [1].</dd> 
<dt><b>-r </b><i>xres</i><b>x</b><i>yres</i></dt> 
<dd>Set device resolution in pixels/inch [1200x600].</dd> 
<dt><b>-s </b><i>source</i></dt> 
<dd>Source (InputSlot) code to send to printer [7]. <table> <tr style="border-left-style: solid;"> <td style="text-align: right;">1</td> <td style="border-right-style: solid;">upper</td> <td style="text-align: right;">4</td> <td>manual</td> </tr> <tr style="border-left-style: solid;"> <td style="text-align: right;">2</td> <td style="border-right-style: solid;">lower</td> <td style="text-align: right;">7</td> <td>auto</td> </tr> </table> </dd> 
<dt><b>-t</b></dt> 
<dd>Draft mode. Every other pixel is white.</dd> 
<dt><b>-T </b><i>density</i></dt> 
<dd>Print density (1-5). The default is 3 (medium).</dd> 
<dt><b>-J </b><i>filename</i></dt> 
<dd>Filename string to send to printer.</dd> 
<dt><b>-U </b><i>username</i></dt> 
<dd>Username string to send to printer.</dd>
</dl> <h3>Printer Tweaking Options</h3>
<p>These are the options used to customize the operation of <b>foo2zjs</b> for a particular printer.</p>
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
<dt><b>-z </b><i>model</i></dt> 
<dd>Model. Default is 0. <table> <tr> <td>0</td> <td>KM 2300DL / HP 1000 / HP 1005</td> </tr> <tr> <td>1</td> <td>HP 1018 / HP 1020 / HP 1022</td> </tr> <tr> <td>2</td> <td>HP Pro P1102 / P1566 / P1606dn</td> </tr> <tr> <td>3</td> <td>HP Pro CP1025</td> </tr> </table> </dd>
</dl> <h3>Debugging Options</h3>
<p>These options are used for debugging <b>foo2zjs</b>.</p>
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
| foo2zjs -r1200x600 -g10200x6600 -p1 &gt;testpage.zm</pre> <p>Create a color ZJS stream:</p>
 <pre>gs -q -dBATCH -dSAFER -dQUIET -dNOPAUSE  
    -sPAPERSIZE=letter -g10200x6600 -r1200x600 -sDEVICE=bitcmyk  
    -sOutputFile=- - &lt; testpage.ps  
| foo2zjs -r1200x600 -g10200x6600 -p1 &gt;testpage.zc</pre>  <h2>FILES</h2>
<p><b>/usr/bin/foo2zjs</b></p> <h2>SEE ALSO</h2>
<p><b>foo2zjs-wrapper</b>(1), <b>zjsdecode</b>(1)</p> <h2>AUTHOR</h2>
<p>Rick Richardson &lt;rick.richardson@comcast.net&gt; <br/> http://foo2zjs.rkkda.com/</p>
