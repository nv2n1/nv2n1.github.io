---

title: "pamperspective(1)"
name: "pamperspective"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamperspective/"
description: "pamperspective – a reverse scanline renderer for Netpbm images"
---

<p> pamperspective &#8211; a reverse scanline renderer for Netpbm images</p>
<h2>SYNOPSIS</h2>
<pre><code>
pamperspective
    [--bottom_margin = num]
    [--detail = num]
    [--frame_include = bool]
    [--height = num]
    [--include = [ x1, y1; x2, y2;... ]]
    [--input_system = spec]
    [--input_unit = spec]
    [--interpolation = spec]
    [--left_margin = num]
    [--margin = num]
    [--output_system = spec]
    [--proportion = spec]
    [--ratio = num]
    [--right_margin = num]
    [--top_margin = num]
    [--width = num]{
        {upper_left_x upper_left_y upper_right_x upper_right_y
             lower_left_x lower_left_y lower_right_x lower_right_y} |
        {
            {--upper_left_x | --ulx} = upper_left_x{--upper_left_y | --uly} = upper_left_y{--upper_right_x | --urx} = upper_right_x{--upper_right_y | --ury} = upper_right_y{--lower_left_x | --llx} = lower_left_x{--lower_left_y | --lly} = lower_left_y{--lower_right_x | --lrx} = lower_right_x{--lower_right_y | --lry} = lower_right_y}}
        [infile]
</code></pre>
<h2>OPTION USAGE</h2>
<p> Minimum unique abbreviation of option is acceptable. (But note that shortest unique prefixes might be longer in future versions of the program.) You may use single hyphens instead of double hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value. All options starting with hyphens may be given in any order. </p>
<h2>DESCRIPTION</h2>
<p> This program is part of <code><a href="/docs/linux/man/1-netpbm/">Netpbm</a></code>(1) </p>
<p> <code>pamperspective</code> reads a Netpbm image as input and produces a Netpbm image of the same format as output. </p>
<p> <code>pamperspective</code> interprets the input image as a perspective projection of another image which is in a plane oblique to that of the input image. For example, a photograph of a painting, taken at an angle. The arguments <i>upper_left_x</i> &#8230; <i>lower_right_y</i> specify a quadrilateral in the photograph that <code>pamperspective</code> assumes corresponds to a parallelogram in the painting. The output image consists of this parallelogram, sheared to a rectangle. In this way <code>pamperspective</code> undoes the effect of a raytracer or scanline renderer. </p>
<p> Note that if the input image is a projection of a solid scene, rather than a plane, the result is like a different camera angle on that scene, to the extent that the scene is shallow from the other angle. </p>
<p> The input is from <i>infile</i>, or from Standard Input, if <i>infile</i> is not specified. The output is to Standard Output. </p>
<h2>OPTIONS</h2>
<p> For options of the form <code>--name=</code><i>num</i>, You can specify the value <i>num</i> in any of the traditional ways. Additionally, you can specify it as <i>num1</i>/<i>num2</i>, where <i>num1</i> and <i>num2</i> are specified traditionally. This is useful for specifying a width/height ratio of 4/3, without having to write infinitely many digits. Where <i>num</i> is supposed to be a natural number, <code>pamperspective</code> does not allow this format. </p>
<h3>Quadrilateral specification options</h3>
<dl>
<dt><code>--upper_left_x=</code><i>num</i></dt>
<dt><code>--ulx=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; This specifies the horizontal coordinate of the upper left<br/>
&nbsp;&nbsp;vertex of the quadrilateral.&nbsp;&nbsp;The meaning of&nbsp;&#8216;upper left&#8217;&nbsp;is<br/>
&nbsp;&nbsp;relative to the output image.&nbsp;&nbsp;The interpretation of&nbsp;<i>num</i><br/>
&nbsp;&nbsp;depends on the values for&nbsp;<code>--input_system</code>&nbsp;and<br/>
&nbsp;&nbsp;<code>--input_unit</code>. </p>
</dd><dt><code>--upper_left_y=</code><i>num</i></dt>
<dt><code>--uly=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; This specifies the vertical coordinate of the upper left vertex<br/>
&nbsp;&nbsp;of the quadrilateral.&nbsp;&nbsp;The meaning of&nbsp;&#8216;upper left&#8217;&nbsp;is relative to<br/>
&nbsp;&nbsp;the output image.&nbsp;&nbsp;The interpretation of&nbsp;<i>num</i>&nbsp;depends on the<br/>
&nbsp;&nbsp;values for&nbsp;<code>--input_system</code>&nbsp;and&nbsp;<code>--input_unit</code>. </p>
</dd><dt><code>--upper_right_x=</code><i>num</i></dt>
<dt><code>--urx=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; This specifies the horizontal coordinate of the upper right<br/>
&nbsp;&nbsp;vertex of the quadrilateral.&nbsp;&nbsp;The meaning of&nbsp;&#8216;upper right&#8217;&nbsp;is<br/>
&nbsp;&nbsp;relative to the output image.&nbsp;&nbsp;The interpretation of&nbsp;<i>num</i><br/>
&nbsp;&nbsp;depends on the values for&nbsp;<code>--input_system</code>&nbsp;and<br/>
&nbsp;&nbsp;<code>--input_unit</code>. </p>
</dd><dt><code>--upper_right_y=</code><i>num</i></dt>
<dt><code>--ury=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; This specifies the vertical coordinate of the upper right vertex<br/>
&nbsp;&nbsp;of the quadrilateral.&nbsp;&nbsp;The meaning of&nbsp;&#8216;upper right&#8217;&nbsp;is relative to<br/>
&nbsp;&nbsp;the output image.&nbsp;&nbsp;The interpretation of&nbsp;<i>num</i>&nbsp;depends on the<br/>
&nbsp;&nbsp;values for&nbsp;<code>--input_system</code>&nbsp;and&nbsp;<code>--input_unit</code>. </p>
</dd><dt><code>--lower_left_x=</code><i>num</i></dt>
<dt><code>--llx=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; This specifies the horizontal coordinate of the lower left<br/>
&nbsp;&nbsp;vertex of the quadrilateral.&nbsp;&nbsp;The meaning of&nbsp;&#8216;lower left&#8217;&nbsp;is<br/>
&nbsp;&nbsp;relative to the output image.&nbsp;&nbsp;The interpretation of&nbsp;<i>num</i><br/>
&nbsp;&nbsp;depends on the values for&nbsp;<code>--input_system</code>&nbsp;and<br/>
&nbsp;&nbsp;<code>--input_unit</code>. </p>
</dd><dt><code>--lower_left_y=</code><i>num</i></dt>
<dt><code>--lly=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; This specifies the vertical coordinate of the lower left vertex<br/>
&nbsp;&nbsp;of the quadrilateral.&nbsp;&nbsp;The meaning of&nbsp;&#8216;lower left&#8217;&nbsp;is relative to<br/>
&nbsp;&nbsp;the output image.&nbsp;&nbsp;The interpretation of&nbsp;<i>num</i>&nbsp;depends on the<br/>
&nbsp;&nbsp;values for&nbsp;<code>--input_system</code>&nbsp;and&nbsp;<code>--input_unit</code>. </p>
</dd><dt><code>--lower_right_x=</code><i>num</i></dt>
<dt><code>--lrx=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; This specifies the horizontal coordinate of the lower right<br/>
&nbsp;&nbsp;vertex of the quadrilateral.&nbsp;&nbsp;The meaning of&nbsp;&#8216;lower right&#8217;&nbsp;is<br/>
&nbsp;&nbsp;relative to the output image.&nbsp;&nbsp;The interpretation of&nbsp;<i>num</i><br/>
&nbsp;&nbsp;depends on the values for&nbsp;<code>--input_system</code>&nbsp;and<br/>
&nbsp;&nbsp;<code>--input_unit</code>. </p>
</dd><dt><code>--lower_right_y=</code><i>num</i></dt>
<dt><code>--lry=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; This specifies the vertical coordinate of the lower right vertex<br/>
&nbsp;&nbsp;of the quadrilateral.&nbsp;&nbsp;The meaning of&nbsp;&#8216;lower right&#8217;&nbsp;is relative to<br/>
&nbsp;&nbsp;the output image.&nbsp;&nbsp;The interpretation of&nbsp;<i>num</i>&nbsp;depends on the<br/>
&nbsp;&nbsp;values for&nbsp;<code>--input_system</code>&nbsp;and&nbsp;<code>--input_unit</code>. </p>
</dd><dt><code>--input_system=</code><i>system</i></dt>
<dt><code>--input_unit=</code><i>unit</i></dt>
<dd>
<p>&nbsp;&nbsp; The input image consists of pixels, which are, from the point of<br/>
&nbsp;&nbsp;view of a scanline renderer, solid squares.&nbsp;&nbsp;These options specify<br/>
&nbsp;&nbsp;how the coordinates are interpreted: </p>
</dd><dt><i>system</i>=<code>lattice</code>, <i>unit</i>=<code>image</code></dt>
<dd>
<p>&nbsp; (0,0) refers to the upper left corner of the upper left pixel<br/>
&nbsp;and&nbsp;(1,1)&nbsp;refers to the lower right corner of the lower right<br/>
&nbsp;pixel. </p>
</dd><dt><i>system</i>=<code>lattice</code>, <i>unit</i>=<code>pixel</code></dt>
<dd>
<p>&nbsp; (0,0) refers to the upper left corner of the upper left pixel<br/>
&nbsp;and&nbsp;(<i>width</i>,<i>height</i>)&nbsp;refers to the lower right corner<br/>
&nbsp;of the lower right pixel.&nbsp;&nbsp;Here&nbsp;<i>width</i>&nbsp;and&nbsp;<i>height</i>&nbsp;are<br/>
&nbsp;the width and height of the input image. </p>
</dd><dt><i>system</i>=<code>pixel</code>, <i>unit</i>=<code>image</code></dt>
<dd>
<p>&nbsp; (0,0) refers to the center of the upper left pixel and (1,1)<br/>
&nbsp;refers to the center of the lower right pixel. </p>
</dd><dt><i>system</i>=<code>pixel</code>, <i>unit</i>=<code>pixel</code></dt>
<dd>
<p>&nbsp; (0,0) refers to the center of the upper left pixel and<br/>
&nbsp;(<i>width</i>-1,<i>height</i>-1)&nbsp;refers to the center of the lower<br/>
&nbsp;right pixel.&nbsp;&nbsp;Here&nbsp;<i>width</i>&nbsp;and&nbsp;<i>height</i>&nbsp;are the width<br/>
&nbsp;and height of the input image. </p>
<p>&nbsp;&nbsp;The defaults are&nbsp;<code>--input_system</code>=<code>lattice</code>&nbsp;and<br/>
&nbsp;&nbsp;<code>--input_unit</code>=<code>pixel</code>.&nbsp;&nbsp;Point-and-click front ends should<br/>
&nbsp;&nbsp;use&nbsp;<code>--input_system</code>=<code>pixel</code>. </p>
</dd></dl>
<h3>Frame Options</h3>
<p> By default <code>pamperspective</code> outputs exactly the above parallelogram, sheared to a rectangle. With the following options, it is possible to make <code>pamperspective</code> output a larger or smaller portion, which we call the &#8216;visible part.&#8217; We refer to the default rectangle as the &#8216;frame.&#8217; The visible part is always a rectangle the axes of which are parallel to those of the frame. </p>
<p> The frame options are additive. All the parts of the image specified by either margin options, <code>--frame_include</code>, or <code>--include</code> (or their defaults) are in the visible part. The visible part is the smallest possible rectangle that contains the parts specified those three ways. </p>
<p> The visible part must have nonzero size. That means if you specify <code>--frame_include=no</code> (overriding the default), you&#8217;ll need to specify other frame options in order to have something in the visible part. </p>
<dl>
<dt>[<code>--margin=</code><i>num</i>]</dt>
<dd>
<p>&nbsp;&nbsp; This specifies an area surrounding the frame that is to be<br/>
&nbsp;&nbsp;included in the visible part.&nbsp;&nbsp;The units of&nbsp;<i>num</i>&nbsp;are the width<br/>
&nbsp;&nbsp;of the frame for the horizontal extensions and the height of the<br/>
&nbsp;&nbsp;frame for vertical extensions. </p>
<p> For example, <code>--margin=1</code> makes the visible part 9 times as large,<br/>
&nbsp;&nbsp;because it makes the visible part extend one frame&#8217;s worth to the left<br/>
&nbsp;&nbsp;of the frame, one frame&#8217;s worth to the right, one frame&#8217;s worth above<br/>
&nbsp;&nbsp;the frame, and one frame&#8217;s worth below the frame, for a total of<br/>
&nbsp;&nbsp;3 frames&#8217;&nbsp;worth in both dimensions. </p>
<p> A negative value has an effect only if you specify<br/>
&nbsp;&nbsp;<code>--frame_include=no</code>.&nbsp;&nbsp;The default is no margin. </p>
<p> The individual margin options below override this common margin<br/>
&nbsp;&nbsp;setting. </p>
</dd><dt>[<code>--top_margin=</code><i>num</i>]</dt>
<dt>[<code>--left_margin=</code><i>num</i>]</dt>
<dt>[<code>--right_margin=</code><i>num</i>]</dt>
<dt>[<code>--bottom_margin=</code><i>num</i>]</dt>
<dd>
<p>&nbsp;&nbsp; These are like <code>--margin</code>, but they specify only one of<br/>
&nbsp;&nbsp;the 4 sides.&nbsp;&nbsp;The default value for each is the value&nbsp;(or default)&nbsp;of<br/>
&nbsp;&nbsp;<code>--margin</code>. </p>
</dd><dt>[<code>--frame_include=</code><i>bool</i>]</dt>
<dd>
<p>&nbsp;&nbsp; Valid values for <i>bool</i> are: </p>
</dd><dt><code>yes</code></dt>
<dt><code>true</code></dt>
<dt><code>on</code></dt>
<dd>
<p>&nbsp; The frame itself is in the visible part. </p>
</dd><dt><code>no</code></dt>
<dt><code>false</code></dt>
<dt><code>off</code></dt>
<dd>
<p>&nbsp; The frame itself is not necessarily in the visible part<br/>
&nbsp;(but it could be if other options cause it to be). </p>
<p>&nbsp;&nbsp;The default value is&nbsp;<code>yes</code> </p>
</dd><dt><code>--include=[</code><i>x1</i>,<i>y1</i>;<i>x2</i>,<i>y2</i>; &#8230;]</dt>
<dd>
<p>&nbsp;&nbsp; The visible part is made large enough such that every point<br/>
&nbsp;&nbsp;(<i>x1</i>,<i>y1</i>),&nbsp;(<i>x2</i>,<i>y2</i>), of the&nbsp;<i>input</i>&nbsp;image is&nbsp;<br/>
&nbsp;&nbsp;visible.&nbsp;&nbsp;The meaning of&nbsp;<i>x</i>&nbsp;and&nbsp;<i>y</i>&nbsp;is determined by<br/>
&nbsp;&nbsp;<code>--input_system</code>&nbsp;and&nbsp;<code>--input_unit</code>.&nbsp;&nbsp;You can specify any<br/>
&nbsp;&nbsp;number of semicolon-delimited points, including zero. </p>
<p> If you&#8217;re supplying these options via a Unix command shell, be<br/>
&nbsp;&nbsp;sure to use proper quoting, because semicolon&nbsp;(<code>;</code>)&nbsp;is usually<br/>
&nbsp;&nbsp;a shell control character. </p>
<p>&nbsp;&nbsp;</dd></dl>
<p> The frame options were new in Netpbm 10.25 (October 2004). </p>
<h3>Output Size Options</h3>
<dl>
<dt><code>--width=</code><i>width</i></dt>
<dt><code>--height=</code><i>height</i></dt>
<dd>
<p>&nbsp;&nbsp; These specify the size of the output image in horizontal and<br/>
&nbsp;&nbsp;vertical direction.&nbsp;&nbsp;The values are numbers of pixels, so only<br/>
&nbsp;&nbsp;natural numbers are valid.&nbsp;&nbsp;These values override the default<br/>
&nbsp;&nbsp;means to determine the output size. </p>
</dd><dt><code>--detail=</code><i>num</i></dt>
<dd>
<p>&nbsp;&nbsp; If you do not specify <code>--width</code>, <code>pamperspective</code><br/>
&nbsp;&nbsp;determines the width of the output image such that moving&nbsp;<i>num</i><br/>
&nbsp;&nbsp;output pixels horizontally does not change the corresponding pixel<br/>
&nbsp;&nbsp;coordinates of the input image by more than 1.<br/>
&nbsp;&nbsp;<code>pamperspective</code>&nbsp;determines the height of the output image<br/>
&nbsp;&nbsp;analogously.&nbsp;&nbsp;The default value is 1. </p>
</dd><dt><code>--proportion=</code><i>prop</i></dt>
<dt><code>--ratio=</code><i>ratio</i></dt>
<dd>
<p>&nbsp;&nbsp; Valid values for <i>prop</i> are: </p>
</dd><dt><code>free</code></dt>
<dd>
<p>&nbsp; In this case <code>--ratio</code> does not have any effect. </p>
</dd><dt><code>fixed</code></dt>
<dd> After the width and height are determined<br/>
&nbsp;according to&nbsp;<code>--detail</code>, one of both will be increased, in<br/>
&nbsp;order to obtain width/height=<i>ratio</i>. </dd>
<p>&nbsp;&nbsp;The defaults are&nbsp;<code>--proportion</code>=<code>free</code>&nbsp;and<br/>
&nbsp;&nbsp;<code>--ratio</code>=1. </p>
</dl>
<h3>Output Options</h3>
<dl>
<dt><code>--output_system=</code><i>spec</i></dt>
<dd>
<p>&nbsp;&nbsp; The output image consists of pixels, which are, from the point<br/>
&nbsp;&nbsp;of view of a scanline renderer, solid squares.&nbsp;&nbsp;This option<br/>
&nbsp;&nbsp;specifies how the four vertices of the quadrilateral correspond to<br/>
&nbsp;&nbsp;the pixels of the output image.&nbsp;&nbsp;Valid values for&nbsp;<i>spec</i>&nbsp;are: </p>
</dd><dt><code>lattice</code></dt>
<dd>
<p>&nbsp; The upper left vertex corresponds to the upper left corner of<br/>
&nbsp;the upper left pixel and The lower right vertex corresponds to the<br/>
&nbsp;lower right corner of the lower right<br/>
&nbsp;pixel. </p>
</dd><dt><code>pixel</code></dt>
<dd>
<p>&nbsp; The upper left vertex corresponds to the center of the upper<br/>
&nbsp;left pixel and The lower right vertex corresponds to the center of<br/>
&nbsp;the lower right pixel. </p>
<p>&nbsp;&nbsp;The default value is&nbsp;<code>lattice</code>.&nbsp;&nbsp;Point-and-click front ends<br/>
&nbsp;&nbsp;should use&nbsp;<code>pixel</code>. </p>
</dd><dt><code>--interpolation=</code><i>spec</i></dt>
<dd>
<p>&nbsp;&nbsp; Usually (centers of) output pixels do not exactly correspond to<br/>
&nbsp;&nbsp;(centers of)&nbsp;input pixels.&nbsp;&nbsp;This option determines how the program<br/>
&nbsp;&nbsp;will choose the new pixels.&nbsp;&nbsp;Valid values for&nbsp;<i>spec</i>&nbsp;are: </p>
</dd><dt><code>nearest</code></dt>
<dd>
<p>&nbsp; The output pixel will be identical to the nearest input<br/>
&nbsp;pixel. </p>
</dd><dt><code>linear</code></dt>
<dd>
<p>&nbsp; The output pixel will be a bilinear interpolation of the four<br/>
&nbsp;surrounding input pixels. </p>
<p>&nbsp;&nbsp;The default value is&nbsp;<code>nearest</code>. </p>
</dd></dl>
<h2>HINTS</h2>
<p> It might be tempting always to use the options <code>--include 0,0;0,1;1,0;1,1</code> (assuming <code>--input_system=lattice</code> and <code>--input_unit=image</code>), so that no part of the input image is missing in the output. There are problems with that: </p>
<dl>
<dt>&bull;</dt>
<dd> If the three dimensional plane defined by the quadrilateral has a<br/>
&nbsp;&nbsp;visible horizon in the input image, then the above asks&nbsp;<code>pamperspective</code><br/>
&nbsp;&nbsp;to include points that cannot ever be part of the output. </dd>
<dt>&bull;</dt>
<dd> If the horizon is not visible, but close to the border of the<br/>
&nbsp;&nbsp;input image, this may result in&nbsp;<i>very</i>&nbsp;large output<br/>
&nbsp;&nbsp;files. Consider a picture of a road. If you ask for a point close to<br/>
&nbsp;&nbsp;the horizon to be included, then this point is far away from the<br/>
&nbsp;&nbsp;viewer. The output will cover many kilometers of road, while<br/>
&nbsp;&nbsp;<code>--detail</code>&nbsp;perhaps makes a pixel represent a square centimeter. </dd>
<p>&nbsp;&nbsp;</dl>
<p> When working with large files <code>pamperspective</code>&#8216;s memory usage might be an issue. In order to keep it small, you should minimize each of the following: </p>
<dl>
<dt>&bull;</dt>
<dd> The vertical range that the top output line consumes in the<br/>
&nbsp;&nbsp;input image; </dd>
<dt>&bull;</dt>
<dd> The vertical range that the bottom output line consumes in the<br/>
&nbsp;&nbsp;input image; </dd>
<dt>&bull;</dt>
<dd> The vertical range from the topmost (with respect to the<br/>
&nbsp;&nbsp;input image)&nbsp;quadrilateral point to the top&nbsp;(with respect to the output&nbsp;<br/>
&nbsp;&nbsp;image)&nbsp;output line. </dd>
<p>&nbsp;&nbsp; </p>
<p> For this purpose you can use <code>pamflip</code> before and/or after <code>pamperspective</code>. Example: Instead of </p>
<pre>
<code>pamperspective 10 0 100 50 0 20 95 100 infile &gt; outfile</code>
</pre>
<p> you can use </p>
<pre>
<code>pamflip -rotate90 infile | 
   pamperspective 50 0 100 5 0 90 20 100 | 
   pamflip -rotate270 &gt; outfile</code>
</pre>
<p>&nbsp;&nbsp;</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-netpbm/">netpbm</a></code>(1) , <code>pam</code>(1) , <code>pnm</code>(1) , <code><a href="/docs/linux/man/1-pamcut/">pamcut</a></code>(1) , <code><a href="/docs/linux/man/1-pamflip/">pamflip</a></code>(1) , <code><a href="/docs/linux/man/1-pnmrotate/">pnmrotate</a></code>(1) , <code><a href="/docs/linux/man/1-pamscale/">pamscale</a></code>(1) , <code><a href="/docs/linux/man/1-pnmshear/">pnmshear</a></code>(1) , <code><a href="/docs/linux/man/1-pnmstitch/">pnmstitch</a></code>(1) </p>
<h2>HISTORY</h2>
<p> Mark Weyer wrote <code>pamperspective</code> in March 2004. </p>
<p> It was new in Netpbm 10.22 (April 2004). </p>
<h2>AUTHOR</h2>
<p> This documentation was written by Mark Weyer. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation. </p>
