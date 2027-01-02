---
title: "ngraph(1)"
name: "ngraph"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ngraph/"
description: "Ngraph – creating scientific 2-dimensional graphs"
---

<p>Ngraph – creating scientific 2-dimensional graphs</p> <h2>SYNOPSIS</h2>
<pre><code>ngraph [options] [data file(s) or ngp file]</code></pre><h2>DESCRIPTION</h2>
<p><i><i>Ngraph</i> is the program to create scientific 2-dimensional graphs</i> for researchers and engineers. Graphs can be exported to PostScript, SVG, PNG or PDF format.</p> <h2>OPTIONS</h2>
<p>Command line options are:</p>
<dl> 
<dt><b>-L file</b></dt> 
<dd>load ngp file</dd> 
<dt><b>-x column</b></dt> 
<dd>data column for the x axis</dd> 
<dt><b>-y column</b></dt> 
<dd>data column for the y axis</dd> 
<dt><b>-X</b></dt> 
<dd>use X axis as the x axis</dd> 
<dt><b>-Y</b></dt> 
<dd>use Y axis as the y axis</dd> 
<dt><b>-U</b></dt> 
<dd>use U axis as the x axis</dd> 
<dt><b>-R</b></dt> 
<dd>use R axis as the y axis</dd> 
<dt><b>-d {mark | line | polygon | curve | diagonal | arrow | rectangle | rectangle_fill | rectangle_solid_fill | errorbar_x | errorbar_y | staircase_x | staircase_y | bar_x | bar_y | bar_fill_x | bar_fill_y | bar_solid_fill_x | bar_solid_fill_y | fit}</b></dt> 
<dd>specify plot type</dd> 
<dt><b>-m type</b></dt> 
<dd>specify mark type (0-89)</dd> 
<dt><b>-o size</b></dt> 
<dd>specify mark size</dd> 
<dt><b>-l style</b></dt> 
<dd>specify line style</dd> 
<dt><b>-w width</b></dt> 
<dd>specify line width</dd> 
<dt><b>-CR n</b></dt> 
<dd>specify red component of the 1st plot color (0-255)</dd> 
<dt><b>-CG n</b></dt> 
<dd>specify green component of the 1st plot color (0-255)</dd> 
<dt><b>-CB n</b></dt> 
<dd>specify blue component of the 1st plot color (0-255)</dd> 
<dt><b>-cr n</b></dt> 
<dd>specify red component of the 2nd plot color (0-255)</dd> 
<dt><b>-cg n</b></dt> 
<dd>specify green component of the 2nd plot color (0-255)</dd> 
<dt><b>-cb n</b></dt> 
<dd>specify blue component of the 2nd plot color (0-255)</dd> 
<dt><b>-s line</b></dt> 
<dd>specify number of the head skip</dd> 
<dt><b>-r step</b></dt> 
<dd>specify number of the read step</dd> 
<dt><b>-f line</b></dt> 
<dd>specify number of the final line</dd> 
<dt><b>-vx n</b></dt> 
<dd>neighbor average of the x data</dd> 
<dt><b>-vy n</b></dt> 
<dd>neighbor average of the y data</dd> 
<dt><b>-mx formula</b></dt> 
<dd>specify math transformation for the x data</dd> 
<dt><b>-my formula</b></dt> 
<dd>specify math transformation for the y data</dd> 
<dt><b>-ex {linear | log | inverse | MJD}</b></dt> 
<dd>specify scale type of the x axis</dd> 
<dt><b>-ey {linear | log | inverse | MJD}</b></dt> 
<dd>specify scale type of the y axis</dd> 
<dt><b>-minx value</b></dt> 
<dd>specify minimum value of x axis</dd> 
<dt><b>-maxx value</b></dt> 
<dd>specify maximum value of x axis</dd> 
<dt><b>-incx value</b></dt> 
<dd>specify increment value of x axis</dd> 
<dt><b>-miny value</b></dt> 
<dd>specify minimum value of y axis</dd> 
<dt><b>-maxy value</b></dt> 
<dd>specify maximum value of y axis</dd> 
<dt><b>-incy value</b></dt> 
<dd>specify increment value of y axis</dd> 
<dt><b>-g</b></dt> 
<dd>load settings from data file</dd> 
<dt><b>-png file</b></dt> 
<dd>convert ngp file to PNG format</dd> 
<dt><b>-pdf file</b></dt> 
<dd>convert ngp file to PDF format</dd> 
<dt><b>-ps file</b></dt> 
<dd>convert ngp file to PostScript format</dd> 
<dt><b>-eps file</b></dt> 
<dd>convert ngp file to Encapsulated PostScript format</dd> 
<dt><b>-svg file</b></dt> 
<dd>convert ngp file to SVG format</dd> 
<dt><b>-gra file</b></dt> 
<dd>convert ngp file to GRA format</dd> 
<dt><b>-dialog</b></dt> 
<dd>show print dialog (with -p option)</dd> 
<dt><b>-p file</b></dt> 
<dd>print ngp file</dd> 
<dt><b>-n</b></dt> 
<dd>output ngp-file to stdout</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show help message</dd> 
<dt><b>-v, --version</b></dt> 
<dd>show version of <i>Ngraph</i></dd> 
<dt><b>-V, --VERSION</b></dt> 
<dd>show detail information about <i>Ngraph</i></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>${HOME}/.Ngraph/Ngraph.nsc</i></dt> 
<dd>start up script</dd> 
<dt><i>${HOME}/.Ngraph/Ngraph.ini</i></dt> 
<dd>configuration file</dd> 
<dt><i>${HOME}/.Ngraph/Ngraph.ngp</i></dt> 
<dd>default graph</dd>
</dl> <h2>AUTHORS</h2>
<p><b>Satoshi ISHIZAKA</b></p>
<p><b>Hiroyuki Ito</b> &lt;ZXB01226@nifty.com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>ngp2</b>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2003 Satoshi ISHIZAKA</p>

<p>Copyright © 2008-2011 Hiroyuki Ito</p>
