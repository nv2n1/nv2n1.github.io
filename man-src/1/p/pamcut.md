---

title: "pamcut(1)"
name: "pamcut"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamcut/"
description: "pamcut – select a rectangular region of a PAM, PBM, PGM, or PPM image"
---

<p>pamcut – select a rectangular region of a PAM, PBM, PGM, or PPM image</p>
 <h2>SYNOPSIS</h2>
<p>pamcut</p><p>[-left colnum]</p><p>[-right colnum]</p><p>[-top rownum]</p><p>[-bottom rownum]</p><p>[-width cols]</p><p>[-height rows]</p><p>[-pad]</p><p>[-cropleft numcols]</p><p>[-cropright numcols]</p><p>[-croptop numrows]</p><p>[-cropbottom numrows]</p><p>[-reportonly]</p><p>[-verbose]</p><p>[left top width height]</p><p>[pnmfile]</p><p>Minimum unique abbreviations of options are acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.</p><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamcut</b> reads a PAM, PBM, PGM, or PPM image as input and extracts the specified rectangle, and produces the same kind of image as output.</p>
<p>You can specify either the rectangle to cut out and keep or specify the edges to crop off and discard, or a combination.</p>
<p>To request edges be cropped off, use options <b>-cropleft</b>, <b>-cropright</b>, <b>-croptop</b>, and <b>-cropbottom</b> to indicate how many rows or columns to discard.</p>
<p>For example, <b>-cropleft=50 -cropright=200</b> means to discard the leftmost 50 and rightmost 200 columns.</p>
<p>To specify the rectangle to keep, use <b>-left</b>, <b>-right</b>, <b>-top</b>, <b>-bottom</b>, <b>-width</b>, <b>-height</b>, and <b>-pad</b> options.</p>
<p>For example, <b>-left=50 -right=200</b> means to keep the 151 columns between Columns 50 and 200 inclusive.</p>
<p>You can code any mixture of the options. What you don't specify defaults. Those defaults are in favor of minimal cutting and in favor of cutting the right and bottom edges off and (with <b>-pad</b>) minimal padding and padding on the right and bottom. It is an error to overspecify, i.e. to specify all three of <b>-left</b>, <b>-right</b>, and <b>-width</b> or <b>-top</b>, <b>-bottom</b>, and <b>-height</b> or <b>right</b> as well as <b>-cropright</b>.</p>
<p>There is an older way to specify the rectangle to keep: positional arguments. Arguments were the only way available before July 2000, but you should not use them in new applications. Options are easier to remember and read, more expressive, and allow you to use defaults.</p>
<p>If you use both options and arguments, the two specifications get mixed in an unspecified way.</p>
<p>To use arguments, specify all four of the <i>left</i>, <i>top</i>, <i>width</i>, and <i>height</i> arguments. <i>left</i> and <i>top</i> have the same effect as specifying them as the argument of a <b>-left</b> or <b>-top</b> option, respectively. <i>width</i> and <i>height</i> have the same effect as specifying them as the argument of a <b>-width</b> or <b>-height</b> option, respectively, where they are positive. Where they are not positive, they have the same effect as specifying one less than the value as the argument to a <b>-right</b> or <b>-bottom</b> option, respectively. (E.g. <i>width</i> = 0 makes the cut go all the way to the right edge). Before July 2000, negative numbers were not allowed for <i>width</i> and <i>height</i>.</p>
<p>Input is from Standard Input if you don't specify the input file <i>pnmfile</i>.</p>
<p>Output is to Standard Output.</p>
<p><b>pamcut</b> works on a multi-image stream. It cuts each image in the stream independently and produces a multi-image stream output. Before Netpbm 10.32 (March 2006), it ignored all but the first image in the stream.</p>
<p>If you are splitting a single image into multiple same-size images, <b>pamdice</b> is faster and easier than running <b>pamcut</b> multiple times.</p>
<p><b>pamcomp</b> is also useful for cutting and padding an image to a certain size. You create a background image of the desired frame dimensions and overlay the subject image on it.</p>
 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamcut</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-left=</b><i>colnum</i></dt> 
<dd>The column number of the leftmost column to be in the output. Columns left of this get cut out. If a nonnegative number, it refers to columns numbered from 0 at the left, increasing to the right. If negative, it refers to columns numbered -1 at the right, decreasing to the left.  </dd> 
<dt><b>-right=</b><i>colnum</i></dt> 
<dd>The column number of the rightmost column to be in the output, numbered the same as for <b>-left.</b> Columns to the right of this get cut out.  </dd> 
<dt><b>-top=</b><i>rownum</i></dt> 
<dd>The row number of the topmost row to be in the output. Rows above this get cut out. If a nonnegative number it refers to rows numbered from 0 at the top, increasing downward. If negative, it refers to columns numbered -1 at the bottom, decreasing upward.  </dd> 
<dt><b>-bottom=</b><i>rownum</i></dt> 
<dd>The row number of the bottom-most row to be in the output, numbered the same as for <b>-top</b>. Rows below this get cut out.  </dd> 
<dt><b>-width=</b><i>cols</i></dt> 
<dd>The number of columns to be in the output. Must be positive.  </dd> 
<dt><b>-height=</b><i>rows</i></dt> 
<dd>The number of rows to be in the output. Must be positive.  </dd> 
<dt><b>-cropleft</b></dt> 
 
<dt><b>-cropright</b></dt> 
 
<dt><b>-croptop</b></dt> 
 
<dt><b>-cropbottom</b></dt> 
<dd>These options tell how many rows or columns to crop from the left, right, top, or bottom edges, respectively. <p>The value must not be negative.</p> <p>These option were new in Netpbm 10.85 (December 2018). Before that, you can achieve the same thing with <b>-left</b>, <b>top</b>, and negative values for <b>-right</b> and <b>-bottom</b>. Remember to subtract one in the latter case; e.g. the equivalent of <b>-cropright=1</b> is <b>-right=-2</b>.</p>  </dd> 
<dt><b>-pad</b></dt> 
<dd>If the rectangle you specify is not entirely within the input image, <b>pamcut</b> fails unless you also specify <b>-pad</b>. In that case, it pads the output with black up to the edges you specify. You can use this option if you need to have an image of certain dimensions and have an image of arbitrary dimensions. <p><b>pnmpad</b> also adds borders to an image, but you specify their width directly.</p> <p><b>pamcomp</b> does a more general form of this padding. Create a background image of the frame dimensions and overlay the subject image on it. You can use options to have the subject image in the center of the frame or against any edge and make the padding any color (the padding color is the color of the background image).</p>  </dd> 
<dt><b>-reportonly</b></dt> 
<dd>This causes <b>pamcut</b> to write to Standard Output a description of the <br/> cutting it would have done instead of producing an output image. See <p>below for a description of this output and ways <br/> to use it.</p> <p>That description is one line of text, containing 8 decimal numbers of <br/> pixels, separated by spaces:</p>   </dd>
</dl>
<ul> <li>column number of left cut</li> <li>column number of right cut</li> <li>row number of top cut</li> <li>row number of bottom cut</li> <li>width of input image</li> <li>height of input image</li> <li>width of output image</li> <li>height of output image  <p>The column number of the left cut is the column number in the input image of the leftmost column of the output image. for the right cut, it is for the rightmost column of the output. Top and bottom are analogous.</p> <p><i>The column and row numbers can be negative</i> if you specified <b>-pad</b> and <b>pamcut</b> would have added padding. Likewise, they can be beyond the right and bottom edge of the input image.</p> <p>Example:</p> <pre>    
      10 109 -1 98 150 80 100 100
    
    </pre> <p>This option was new in Netpbm 11.06 (March 2024).</p>  </li>
</ul>
<dl> 
<dt><b>-verbose</b></dt> 
<dd>Print information about the processing to Standard Error.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pnmcrop/">pnmcrop</a></b>(1), <b><a href="/docs/linux/man/1-pamdice/">pamdice</a></b>(1), <b><a href="/docs/linux/man/1-pamcomp/">pamcomp</a></b>(1), <b><a href="/docs/linux/man/1-pnmpad/">pnmpad</a></b>(1), <b>pamcat</b>(1), <b><a href="/docs/linux/man/1-pgmslice/">pgmslice</a></b>(1), <b>pnm</b>(1)</p>
 <h2>HISTORY</h2>
<p><b>pamcut</b> was derived from <b>pnmcut</b> in Netpbm 9.20 (May 2001). It was the first Netpbm program adapted to the new PAM format and programming library.</p>
<p>The predecessor <b>pnmcut</b> was one of the oldest tools in the Netpbm package.</p>

 <h2>AUTHOR</h2>
<p>Copyright (C) 1989 by Jef Poskanzer.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamcut.html</b></dd>
</dl>
