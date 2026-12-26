---

title: "pamperspective(1)"
name: "pamperspective"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pamperspective/"
description: "pamperspective – a reverse scanline renderer for Netpbm images"
---

<p>pamperspective – a reverse scanline renderer for Netpbm images</p>
 <h2>SYNOPSIS</h2>
<pre><code>pamperspective 
    [--bottom_margin=num]
    [--detail=num]
    [--frame_include=bool]
    [--height=num]
    [--include=[x1,y1;x2,y2; ...]]
    [--input_system=spec]
    [--input_unit=spec]
    [--interpolation=spec]
    [--left_margin=num]
    [--margin=num]
    [--output_system=spec]
    [--proportion=spec]
    [--ratio=num]
    [--right_margin=num]
    [--top_margin=num]
    [--width=num]
    {
      {
        upper_left_x upper_left_y upper_right_x upper_right_y
        lower_left_x lower_left_y lower_right_x lower_right_y
      }
      |
      {
        {--upper_left_x|--ulx}=upper_left_x
        {--upper_left_y|--uly}=upper_left_y
        {--upper_right_x|--urx}=upper_right_x
        {--upper_right_y|--ury}=upper_right_y
        {--lower_left_x|--llx}=lower_left_x
        {--lower_left_y|--lly}=lower_left_y
        {--lower_right_x|--lrx}=lower_right_x
        {--lower_right_y|--lry}=lower_right_y
      }
   }
   [infile]</code></pre><h2>OPTION USAGE</h2>
<p>Minimum unique abbreviation of option is acceptable. (But note that shortest unique prefixes might be longer in future versions of the program.) You may use single hyphens instead of double hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value. All options starting with hyphens may be given in any order.</p>

 <h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pamperspective</b> reads a Netpbm image as input and produces a Netpbm image of the same format as output.</p>
<p><b>pamperspective</b> interprets the input image as a perspective projection of another image which is in a plane oblique to that of the input image. For example, a photograph of a painting, taken at an angle. The arguments <i>upper_left_x</i> ... <i>lower_right_y</i> specify a quadrilateral in the photograph that <b>pamperspective</b> assumes corresponds to a parallelogram in the painting. The output image consists of this parallelogram, sheared to a rectangle. In this way <b>pamperspective</b> undoes the effect of a raytracer or scanline renderer.</p>
<p>Note that if the input image is a projection of a solid scene, rather than a plane, the result is like a different camera angle on that scene, to the extent that the scene is shallow from the other angle.</p>
<p>The input is from <i>infile</i>, or from Standard Input, if <i>infile</i> is not specified. The output is to Standard Output.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pamperspective</b> recognizes the following command line options:</p>
<p>For options of the form <b>--name=</b><i>num</i>, You can specify the value <i>num</i> in any of the traditional ways. Additionally, you can specify it as <i>num1</i>/<i>num2</i>, where <i>num1</i> and <i>num2</i> are specified traditionally. This is useful for specifying a width/height ratio of 4/3, without having to write infinitely many digits. Where <i>num</i> is supposed to be a natural number, <b>pamperspective</b> does not allow this format.</p>
 <h3>Quadrilateral Specification Options</h3>
<dl> 
<dt><b>--upper_left_x=</b><i>num</i></dt> 
 
<dt><b>--ulx=</b><i>num</i></dt> 
<dd>  <p>This specifies the horizontal coordinate of the upper left <br/> vertex of the quadrilateral. The meaning of 'upper left' is <br/> relative to the output image. The interpretation of <i>num</i> <br/> depends on the values for <b>--input_system</b> and <br/> <b>--input_unit</b>.</p>  </dd> 
<dt><b>--upper_left_y=</b><i>num</i></dt> 
 
<dt><b>--uly=</b><i>num</i></dt> 
<dd>  <p>This specifies the vertical coordinate of the upper left vertex <br/> of the quadrilateral. The meaning of 'upper left' is relative to <br/> the output image. The interpretation of <i>num</i> depends on the <br/> values for <b>--input_system</b> and <b>--input_unit</b>.</p>  </dd> 
<dt><b>--upper_right_x=</b><i>num</i></dt> 
 
<dt><b>--urx=</b><i>num</i></dt> 
<dd>  <p>This specifies the horizontal coordinate of the upper right <br/> vertex of the quadrilateral. The meaning of 'upper right' is <br/> relative to the output image. The interpretation of <i>num</i> <br/> depends on the values for <b>--input_system</b> and <br/> <b>--input_unit</b>.</p>  </dd> 
<dt><b>--upper_right_y=</b><i>num</i></dt> 
 
<dt><b>--ury=</b><i>num</i></dt> 
<dd>  <p>This specifies the vertical coordinate of the upper right vertex <br/> of the quadrilateral. The meaning of 'upper right' is relative to <br/> the output image. The interpretation of <i>num</i> depends on the <br/> values for <b>--input_system</b> and <b>--input_unit</b>.</p>  </dd> 
<dt><b>--lower_left_x=</b><i>num</i></dt> 
 
<dt><b>--llx=</b><i>num</i></dt> 
<dd>  <p>This specifies the horizontal coordinate of the lower left <br/> vertex of the quadrilateral. The meaning of 'lower left' is <br/> relative to the output image. The interpretation of <i>num</i> <br/> depends on the values for <b>--input_system</b> and <br/> <b>--input_unit</b>.</p>  </dd> 
<dt><b>--lower_left_y=</b><i>num</i></dt> 
 
<dt><b>--lly=</b><i>num</i></dt> 
<dd>  <p>This specifies the vertical coordinate of the lower left vertex <br/> of the quadrilateral. The meaning of 'lower left' is relative to <br/> the output image. The interpretation of <i>num</i> depends on the <br/> values for <b>--input_system</b> and <b>--input_unit</b>.</p>  </dd> 
<dt><b>--lower_right_x=</b><i>num</i></dt> 
 
<dt><b>--lrx=</b><i>num</i></dt> 
<dd>  <p>This specifies the horizontal coordinate of the lower right <br/> vertex of the quadrilateral. The meaning of 'lower right' is <br/> relative to the output image. The interpretation of <i>num</i> <br/> depends on the values for <b>--input_system</b> and <br/> <b>--input_unit</b>.</p>  </dd> 
<dt><b>--lower_right_y=</b><i>num</i></dt> 
 
<dt><b>--lry=</b><i>num</i></dt> 
<dd>  <p>This specifies the vertical coordinate of the lower right vertex <br/> of the quadrilateral. The meaning of 'lower right' is relative to <br/> the output image. The interpretation of <i>num</i> depends on the <br/> values for <b>--input_system</b> and <b>--input_unit</b>.</p>  </dd> 
<dt><b>--input_system=</b><i>system</i></dt> 
 
<dt><b>--input_unit=</b><i>unit</i></dt> 
<dd>  <p>The input image consists of pixels, which are, from the point of <br/> view of a scanline renderer, solid squares. These options specify <br/> how the coordinates are interpreted:</p>   </dd> 
<dt><i>system</i>=<b>lattice</b>, <i>unit</i>=<b>image</b></dt> 
<dd>  <p>(0,0) refers to the upper left corner of the upper left pixel <br/> and (1,1) refers to the lower right corner of the lower right <br/> pixel.</p>  </dd> 
<dt><i>system</i>=<b>lattice</b>, <i>unit</i>=<b>pixel</b></dt> 
<dd>  <p>(0,0) refers to the upper left corner of the upper left pixel <br/> and (<i>width</i>,<i>height</i>) refers to the lower right corner <br/> of the lower right pixel. Here <i>width</i> and <i>height</i> are <br/> the width and height of the input image.</p>  </dd> 
<dt><i>system</i>=<b>pixel</b>, <i>unit</i>=<b>image</b></dt> 
<dd>  <p>(0,0) refers to the center of the upper left pixel and (1,1) <br/> refers to the center of the lower right pixel.</p>  </dd> 
<dt><i>system</i>=<b>pixel</b>, <i>unit</i>=<b>pixel</b></dt> 
<dd>  <p>(0,0) refers to the center of the upper left pixel and <br/> (<i>width</i>-1,<i>height</i>-1) refers to the center of the lower <br/> right pixel. Here <i>width</i> and <i>height</i> are the width <br/> and height of the input image.</p>   <p> <br/> The defaults are <b>--input_system</b>=<b>lattice</b> and <br/> <b>--input_unit</b>=<b>pixel</b>. Point-and-click front ends should <br/> use <b>--input_system</b>=<b>pixel</b>.</p>    </dd>
</dl> <h3>Frame Options</h3>
<p>By default <b>pamperspective</b> outputs exactly the above parallelogram, sheared to a rectangle. With the following options, it is possible to make <b>pamperspective</b> output a larger or smaller portion, which we call the &quot;visible part.&quot; We refer to the default rectangle as the &quot;frame.&quot; The visible part is always a rectangle the axes of which are parallel to those of the frame.</p>
<p>The frame options are additive. All the parts of the image specified by either margin options, <b>--include_frame</b>, or <b>--include</b> (or their defaults) are in the visible part. The visible part is the smallest possible rectangle that contains the parts specified those three ways.</p>
<p>The visible part must have nonzero size. That means if you specify <b>--frame_include=no</b> (overriding the default), you'll need to specify other frame options in order to have something in the visible part.</p>

<dl> 
<dt>[<b>--margin=</b><i>num</i>]</dt> 
<dd>  <p>This specifies an area surrounding the frame that is to be <br/> included in the visible part. The units of <i>num</i> are the width <br/> of the frame for the horizontal extensions and the height of the <br/> frame for vertical extensions.</p> <p>For example, <b>--margin=1</b> makes the visible part 9 times as large, <br/> because it makes the visible part extend one frame's worth to the left <br/> of the frame, one frame's worth to the right, one frame's worth above <br/> the frame, and one frame's worth below the frame, for a total of <br/> 3 frames' worth in both dimensions.</p> <p>A negative value has an effect only if you specify <br/> <b>--frame_include=no</b>. The default is no margin.</p> <p>The individual margin options below override this common margin <br/> setting.</p>   </dd> 
<dt>[<b>--top_margin=</b><i>num</i>]</dt> 
 
<dt>[<b>--left_margin=</b><i>num</i>]</dt> 
 
<dt>[<b>--right_margin=</b><i>num</i>]</dt> 
 
<dt>[<b>--bottom_margin=</b><i>num</i>]</dt> 
<dd>  <p>These are like <b>--margin</b>, but they specify only one of <br/> the 4 sides. The default value for each is the value (or default) of <br/> <b>--margin</b>.</p>   </dd> 
<dt>[<b>--frame_include=</b><i>bool</i>]</dt> 
<dd>  <p>Valid values for <i>bool</i> are:</p>   </dd> 
<dt><b>yes</b></dt> 
 
<dt><b>true</b></dt> 
 
<dt><b>on</b></dt> 
<dd>  <p>The frame itself is in the visible part.</p>  </dd> 
<dt><b>no</b></dt> 
 
<dt><b>false</b></dt> 
 
<dt><b>off</b></dt> 
<dd>  <p>The frame itself is not necessarily in the visible part <br/> (but it could be if other options cause it to be).</p>    <p> <br/> The default value is <b>yes</b></p>  </dd> 
<dt><b>--include=[</b><i>x1</i>,<i>y1</i>;<i>x2</i>,<i>y2</i>; ...]</dt> 
<dd>  <p>The visible part is made large enough such that every point <br/> (<i>x1</i>,<i>y1</i>), (<i>x2</i>,<i>y2</i>), of the <i>input</i> image is <br/> visible. The meaning of <i>x</i> and <i>y</i> is determined by <br/> <b>--input_system</b> and <b>--input_unit</b>. You can specify any <br/> number of semicolon-delimited points, including zero.</p> <p>If you're supplying these options via a Unix command shell, be <br/> sure to use proper quoting, because semicolon (<b>;</b>) is usually <br/> a shell control character.</p>     </dd>
</dl>
<p>The frame options were new in Netpbm 10.25 (October 2004).</p>
 <h3>Output Size Options</h3>
<dl> 
<dt><b>--width=</b><i>width</i></dt> 
 
<dt><b>--height=</b><i>height</i></dt> 
<dd>  <p>These specify the size of the output image in horizontal and <br/> vertical direction. The values are numbers of pixels, so only <br/> natural numbers are valid. These values override the default <br/> means to determine the output size.</p>  </dd> 
<dt><b>--detail=</b><i>num</i></dt> 
<dd>  <p>If you do not specify <b>--width</b>, <b>pamperspective</b> <br/> determines the width of the output image such that moving <i>num</i> <br/> output pixels horizontally does not change the corresponding pixel <br/> coordinates of the input image by more than 1. <br/> <b>pamperspective</b> determines the height of the output image <br/> analogously. The default value is 1.</p>  </dd> 
<dt><b>--proportion=</b><i>prop</i></dt> 
 
<dt><b>--ratio=</b><i>ratio</i></dt> 
<dd>  <p>Valid values for <i>prop</i> are:</p>   </dd> 
<dt><b>free</b></dt> 
<dd>  <p>In this case <b>--ratio</b> does not have any effect.</p>  </dd> 
<dt><b>fixed</b></dt> 
<dd>After the width and height are determined <br/> according to <b>--detail</b>, one of both will be increased, in <br/> order to obtain width/height=<i>ratio</i>.   <p> <br/> The defaults are <b>--proportion</b>=<b>free</b> and <br/> <b>--ratio</b>=1.</p>    </dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt><b>--output_system=</b><i>spec</i></dt> 
<dd>  <p>The output image consists of pixels, which are, from the point <br/> of view of a scanline renderer, solid squares. This option <br/> specifies how the four vertices of the quadrilateral correspond to <br/> the pixels of the output image. Valid values for <i>spec</i> are:</p>   </dd> 
<dt><b>lattice</b></dt> 
<dd>  <p>The upper left vertex corresponds to the upper left corner of <br/> the upper left pixel and The lower right vertex corresponds to the <br/> lower right corner of the lower right <br/> pixel.</p>  </dd> 
<dt><b>pixel</b></dt> 
<dd>  <p>The upper left vertex corresponds to the center of the upper <br/> left pixel and The lower right vertex corresponds to the center of <br/> the lower right pixel.</p>   <p> <br/> The default value is <b>lattice</b>. Point-and-click front ends <br/> should use <b>pixel</b>.</p>  </dd> 
<dt><b>--interpolation=</b><i>spec</i></dt> 
<dd>  <p>Usually (centers of) output pixels do not exactly correspond to <br/> (centers of) input pixels. This option determines how the program <br/> will choose the new pixels. Valid values for <i>spec</i> are:</p>   </dd> 
<dt><b>nearest</b></dt> 
<dd>  <p>The output pixel will be identical to the nearest input <br/> pixel.</p>  </dd> 
<dt><b>linear</b></dt> 
<dd>  <p>The output pixel will be a bilinear interpolation of the four <br/> surrounding input pixels.</p>   <p> <br/> The default value is <b>nearest</b>.</p>    </dd>
</dl> <h2>HINTS</h2>
<p>It might be tempting always to use the options <b>--include 0,0;0,1;1,0;1,1</b> (assuming <b>--input_system=lattice</b> and <b>--input_unit=image</b>), so that no part of the input image is missing in the output. There are problems with that:</p>

<ul> <li>If the three dimensional plane defined by the quadrilateral has a <br/> visible horizon in the input image, then the above asks <b>pamperspective</b> <br/> to include points that cannot ever be part of the output.  </li> <li>If the horizon is not visible, but close to the border of the <br/> input image, this may result in <i>very</i> large output <br/> files. Consider a picture of a road. If you ask for a point close to <br/> the horizon to be included, then this point is far away from the <br/> viewer. The output will cover many kilometers of road, while <br/> <b>--detail</b> perhaps makes a pixel represent a square centimeter.   </li>
</ul>
<p>When working with large files <b>pamperspective</b>'s memory usage might be an issue. In order to keep it small, you should minimize each of the following:</p>

<ul> <li>The vertical range that the top output line consumes in the <br/> input image;  </li> <li>The vertical range that the bottom output line consumes in the <br/> input image;  </li> <li>The vertical range from the topmost (with respect to the <br/> input image) quadrilateral point to the top (with respect to the output <br/> image) output line.   <p>For this purpose you can use <b>pamflip</b> before and/or after <b>pamperspective</b>. Example: Instead of</p>  <pre><b>pamperspective 10 0 100 50 0 20 95 100 infile &gt; outfile</b>
    </pre> <p>you can use</p>  <pre><b></b>
<b>pamflip -rotate90 infile | </b>
<b>   pamperspective 50 0 100 5 0 90 20 100 | </b>
<b>   pamflip -rotate270 &gt; outfile</b>
<b></b>
    </pre>  </li>
</ul> <h2>SEE ALSO</h2>
<p><b><b>netpbm</b></b>(1), <b><b>pam</b></b>(1), <b><b>pnm</b></b>(1), <b><b>pamcut</b></b>(1), <b><b>pamflip</b></b>(1), <b><b>pnmrotate</b></b>(1), <b><b>pamscale</b></b>(1), <b><b>pnmshear</b></b>(1), <b><b>pamhomography</b></b>(1), <b><b>pnmstitch</b></b>(1)</p>
 <h2>HISTORY</h2>
<p>Mark Weyer wrote <b>pamperspective</b> in March 2004.</p>
<p>It was new in Netpbm 10.22 (April 2004).</p>

 <h2>AUTHOR</h2>
<p>This documentation was written by Mark Weyer. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pamperspective.html</b></dd>
</dl>
