---
title: "pamhomography(1)"
name: "pamhomography"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamhomography/"
description: "pamhomography – stretch/shrink a quadrilateral region of an image to another quadrilateral shape"
---

<p>&lt;script type=&quot;text/javascript&quot; src=&quot;https://polyfill.io/v3/polyfill.min.js?features=es6&quot;&gt;&lt;/script&gt; &lt;script type=&quot;text/javascript&quot; id=&quot;MathJax-script&quot; async src=&quot;https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js&quot;&gt;&lt;/script&gt;</p> <h2>NAME</h2>
<p>pamhomography - stretch/shrink a quadrilateral region of an image to <br/> another quadrilateral shape</p>

 <h2>SYNOPSIS</h2>
<p>pamhomography [-from=coords] [-to=coords] [-mapfile=map_file] [-view=coords] [-fill=color] [-verbose [pam_file]</p><p>You can abbreviate any option to its shortest unique prefix. You can use two hyphens instead of one to delimit an option. You can separate an option from its value with whitespace instead of =.</p><h2>DESCRIPTION</h2>
<p>This program is part of <a href="http://netpbm.sourceforge.net/">Netpbm</a> .</p>
<p><b>pamhomography</b> stretches and shrinks an arbitrary quadrilateral portion of an input image you specify (not necessarily rectangular), into a new quadrilateral shape you specify, producing a new image.</p>
<p>You can do any <a href="https://en.wikipedia.org/wiki/Affine_transformation#Image_transformation">affine image transformation</a> : translation, reflection, scaling, rotation, and shearing/skewing. However, <b>pamhomography</b> additionally can do <i>bilinear</i> transforms, which means it can warp any quadrilateral to any other quadrilateral, even when this mapping cannot be described using a single set of linear equations. This can be useful, for example, for creating perspective views of rectangular images or for reverse-mapping a perspective view back to a rectangular projection.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see Common Options ), <b>pamhomography</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-from</b>=<i>coords</i></dt> 
<dd> <p>This defines the source quadrilateral. <i>coords</i> is a list of four <br/> integer-valued (<i>x</i>, <i>y</i>) coordinates. If you do not specify the <br/> source with either <b>-from</b> or <b>-mapfile</b>, the source quadrilateral <br/> is the entire input image.</p>   </dd> 
<dt><b>-to</b>=<i>coords</i></dt> 
<dd> <p>This defines the target quadrilateral. <i>coords</i> is a list of four integer-valued (<i>x</i>, <i>y</i>) coordinates. If you do not specify the target with either <b>-to</b> or <b>-mapfile</b>, the target quadrilateral is the same as the entire input image.</p>  </dd> 
<dt><b>-mapfile</b>=<i>map_file</i></dt> 
<dd> <p>This names a text file that describes the mapping from the source to the target quadrilateral. The file <i>map_file</i> must contain either eight integer-valued (<i>x</i>, <i>y</i>) coordinates, being the four source coordinates followed by the corresponding four target coordinates, or only four (<i>x</i>, <i>y</i>) coordinates, being only the four target coordinates. In the latter case, the source quadrilateral is taken to be the four corners of the input image in clockwise order, starting from the upper left.</p> <p>Anything you specify with <b>-to</b> or <b>-from</b> overrides what is in <br/> this file.</p>   </dd> 
<dt><b>-view</b>=<i>coords</i></dt> 
<dd> <p>This defines the target view. <i>coords</i> is a list of two integer-valued (<i>x</i>, <i>y</i>) coordinates: the upper left and lower right boundaries, respectively, of the pixels that will be visible in the output image. If <b>-view</b> is not specified, the target view will fit precisely the target quadrilateral.</p>   </dd> 
<dt><b>-fill</b>=<i>color</i></dt> 
<dd> <p>This is the color with which the program fills all pixels that lie outside of the target quadrilateral. Specify the color as described for the argument of the pnm_parsecolor() library routine .</p> <p>The default is black, and for images with a transparency plane, transparent.</p>    </dd> 
<dt><b>-verbose</b></dt> 
<dd>This makes the program issue some informational messages about what it is doing.   </dd>
</dl>
<p>Cooordinates should normally be specified in clockwise order. The syntax is fairly flexible: all characters other than the plus sign, minus sign, and digits are treated as separators. Although coordinates need to be integers, they may lie outside the image's boundary.</p>
 <h2>PARAMETERS</h2>
<p><b>pamhomography</b>'s only parameter, <i>pam_file</i>, is the name of the <br/> file containing the input image. If you don't specify <i>pam_file</i>, the <br/> image comes from Standard Input.</p>

 <h2>NOTES</h2>
<p>The output image uses the same Netpbm format as the input image.</p>
<p>Simple transformations are best handled by other Netpbm programs, such as those listed in the 'SEE ALSO' section below. Use <b>pamhomography</b> for more sophisticated transformations such as perspective adjustments, rotations around an arbitrary point in the image, extraction of non-rectangular quadrilaterals, shearings by coordinates rather than by angle, and, in general, all transformations that are most easily expressed as mapping four points in one image to four points in another image.</p>
 <h2>EXAMPLES</h2>
<p>The following examples use the <a href="park_row.ppm">park_row.ppm</a> test image, which is a <a href="https://commons.wikimedia.org/wiki/File:15_Park_Row_3.JPG"> <br/> photograph of New York City's Park Row Building</a> , scaled to 441&amp;times;640, converted to a PPM file, and redistributed under the terms of the <a href="https://en.wikipedia.org/wiki/GNU_Free_Documentation_License"> <br/> GFDL</a> .</p>
<p>The first example showcases the real power of bilinear transformations. Assuming <i>park_row_rect.map</i> has the following contents:</p>

<pre>      (0,  0) (440,   0) (440, 639)  (0, 639)<i></i></pre>
<p>then</p>

<p>projects the building's facade from a perspective view to a rectilinear front-on view. Remember that <b>pamhomography</b> ignores the parentheses and commas used in <i>park_row_rect.map</i>; they merely make the file more human-readable. We equivalently could have written</p>

<p>or any of myriad other variations.</p>
<p><b>pamhomography</b> can warp the image to a trapezoid to make it look like it's leaning backwards in 3-D:</p>

<p>As a very simple example,</p>

<p>flips the image left-to-right. Note that in this case the target quadrilateral's coordinates are listed in counterclockwise order because that represents the correspondence between points (0, 0) &amp;harr; (440, 0) and (0, 639) &amp;harr; (639, 0).</p>
<p>Scaling is also straightforward. The following command scales down the image from 441&amp;times;640 to 341&amp;times;540:</p>

<p>Let's add 100 pixels of tan border to the above. We use <b>-view</b> and <b>-fill</b> to accomplish that task:</p>

<p>We can add a border without having to scale the image:</p>

<p>The <b>-view</b> option can also be used to extract a rectangle out of an image, discarding the rest of the image:</p>

<p>Specifying the same set of coordinates to <b>-from</b> and <b>-to</b> has the same effect but also allows you to extract non-rectangular quadrilaterals from an image:</p>

<p>Rotation is doable but takes some effort. The challenge is that you need to compute the rotated coordinates yourself. The matrix expression to rotate points \((x_1, y_1)\) \((x_2, y_2)\), \((x_3, y_3)\), and \((x_4, y_4)\) clockwise by \(\theta\) degrees around point \((c_x, c_y)\) is</p>
<p>\[ \begin{bmatrix} 1 &amp; 0 &amp; c_x \\ 0 &amp; 1 &amp; c_y \\ 0 &amp; 0 &amp; 1 \end{bmatrix} \begin{bmatrix} \cos \theta &amp; -\sin \theta &amp; 0 \\ \sin \theta &amp; \cos \theta &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{bmatrix} \begin{bmatrix} 1 &amp; 0 &amp; -c_x \\ 0 &amp; 1 &amp; -c_y \\ 0 &amp; 0 &amp; 1 \end{bmatrix} \begin{bmatrix} x_1 &amp; x_2 &amp; x_3 &amp; x_4 \\ y_1 &amp; y_2 &amp; y_3 &amp; y_4 \\ 1 &amp; 1 &amp; 1 &amp; 1 \end{bmatrix} \quad. \]</p>
<p>For example, to rotate <i>park_row.ppm</i> 30&amp;deg; clockwise around (220, 320) you would compute</p>
<p>\[ \begin{bmatrix} 1 &amp; 0 &amp; 220 \\ 0 &amp; 1 &amp; 320 \\ 0 &amp; 0 &amp; 1 \end{bmatrix} \begin{bmatrix} \cos 30^{\circ} &amp; -\sin 30^{\circ} &amp; 0 \\ \sin 30^{\circ} &amp; \cos 30^{\circ} &amp; 0 \\ 0 &amp; 0 &amp; 1 \end{bmatrix} \begin{bmatrix} 1 &amp; 0 &amp; -220 \\ 0 &amp; 1 &amp; -320 \\ 0 &amp; 0 &amp; 1 \end{bmatrix} \begin{bmatrix} 0 &amp; 440 &amp; 440 &amp; 0 \\ 0 &amp; 0 &amp; 639 &amp; 639 \\ 1 &amp; 1 &amp; 1 &amp; 1 \end{bmatrix} = \begin{bmatrix} 189.4744 &amp; 570.5256 &amp; 251.0256 &amp; -130.0256 \\ -67.1281 &amp; 152.8719 &amp; 706.2621 &amp; 486.2621 \\ 1.0000 &amp; 1.0000 &amp; 1.0000 &amp; 1.0000 \end{bmatrix} \quad, \]</p>
<p>round these coordinates to integers, transpose the matrix, and produce the following map file, <i>park_row_rot30.map</i>:</p>

<pre>     571  153
     251  706
    -130  486<i></i></pre>
<p>(These are the 'to' coordinates; we use the default, full-image 'from' coordinates.) The mapping then works as in all of the preceding examples:</p>

 <h2>SEE ALSO</h2>
<ul> <li><b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-pamenlarge/">pamenlarge</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-pamflip/">pamflip</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-pamperspective/">pamperspective</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-pamscale/">pamscale</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-pamstretch/">pamstretch</a></b>(1)</li> <li><b>pam</b>(1)</li> <li><b><a href="/docs/linux/man/1-pnmmargin/">pnmmargin</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-pnmpad/">pnmpad</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-pnmrotate/">pnmrotate</a></b>(1)</li> <li><b><a href="/docs/linux/man/1-pnmshear/">pnmshear</a></b>(1)    </li>
</ul> <h2>HISTORY</h2>
<p><b>pamhomography</b> was new in Netpbm 10.94 (March 2021).</p>

 <h2>AUTHOR</h2>
<p>Copyright © 2020 Scott Pakin, <i>scott+pbm@pakin.org</i></p>

 <h2>Table of Contents</h2>
<ul> <li>SYNOPSIS </li> <li>DESCRIPTION </li> <li>OPTIONS </li> <li>PARAMETERS </li> <li>NOTES </li> <li>EXAMPLES </li> <li>SEE ALSO </li> <li>HISTORY </li> <li>AUTHOR </li>
</ul> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamhomography.html</b></dd>
</dl>
