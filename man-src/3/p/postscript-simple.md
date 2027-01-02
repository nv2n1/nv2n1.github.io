---
title: "PostScript::Simple(3)"
name: "postscript-simple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-postscript-simple/"
description: "PostScript::Simple – Produce PostScript files from Perl"
---

<p>PostScript::Simple – Produce PostScript files from Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use PostScript::Simple;
    
    # create a new PostScript object
    $p = new PostScript::Simple(papersize =&gt; "A4",
                                colour =&gt; 1,
                                eps =&gt; 0,
                                units =&gt; "in");
    
    # create a new page
    $p-&gt;newpage;
    
    # draw some lines and other shapes
    $p-&gt;line(1,1, 1,4);
    $p-&gt;linextend(2,4);
    $p-&gt;box(1.5,1, 2,3.5);
    $p-&gt;circle(2,2, 1);
    $p-&gt;setlinewidth( 0.01 );
    $p-&gt;curve(1,5, 1,7, 3,7, 3,5);
    $p-&gt;curvextend(3,3, 5,3, 5,5);
    
    # draw a rotated polygon in a different colour
    $p-&gt;setcolour(0,100,200);
    $p-&gt;polygon({rotate=&gt;45}, 1,1, 1,2, 2,2, 2,1, 1,1);
    
    # add some text in red
    $p-&gt;setcolour("red");
    $p-&gt;setfont("Times-Roman", 20);
    $p-&gt;text(1,1, "Hello");
    
    # write the output to a file
    $p-&gt;output("file.ps");</code></pre><h2>DESCRIPTION</h2>
<p>PostScript::Simple allows you to have a simple method of writing PostScript files from Perl. It has graphics primitives that allow lines, curves, circles, polygons and boxes to be drawn. Text can be added to the page using standard PostScript fonts.</p>
<p>The images can be single page EPS files, or multipage PostScript files. The image size can be set by using a recognised paper size (&quot;&quot;A4&quot;&quot;, for example) or by giving dimensions. The units used can be specified (&quot;&quot;mm&quot;&quot; or &quot;&quot;in&quot;&quot;, etc) and are the same as those used in TeX. The default unit is a bp, or a PostScript point, unlike TeX.</p> <h2>PREREQUISITES</h2>
<p>This module requires &quot;strict&quot; and &quot;Exporter&quot;.</p> <h3>EXPORT</h3>
<p>None.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new(options)&quot;</dt> 
<dd>Create a new PostScript::Simple object. The different options that can be set are:</dd>
</dl> <dl> 
<dt>units</dt> 
<dd>Units that are to be used in the file. Common units would be &quot;mm&quot;, &quot;in&quot;, &quot;pt&quot;, &quot;bp&quot;, and &quot;cm&quot;. Others are as used in TeX. (Default: &quot;bp&quot;)</dd> 
<dt>xsize</dt> 
<dd>Specifies the width of the drawing area in units.</dd> 
<dt>ysize</dt> 
<dd>Specifies the height of the drawing area in units.</dd> 
<dt>papersize</dt> 
<dd>The size of paper to use, if &quot;xsize&quot; or &quot;ysize&quot; are not defined. This allows a document to easily be created using a standard paper size without having to remember the size of paper using PostScript points. Valid choices are currently &quot;&quot;A3&quot;&quot;, &quot;&quot;A4&quot;&quot;, &quot;&quot;A5&quot;&quot;, and &quot;&quot;Letter&quot;&quot;.</dd> 
<dt>landscape</dt> 
<dd>Use the landscape option to rotate the page by 90 degrees. The paper dimensions are also rotated, so that clipping will still work. (Note that the printer will still think that the paper is portrait.) (Default: 0)</dd> 
<dt>copies</dt> 
<dd>Set the number of copies that should be printed. (Default: 1)</dd> 
<dt>clip</dt> 
<dd>If set to 1, the image will be clipped to the xsize and ysize. This is most useful for an EPS image. (Default: 0)</dd> 
<dt>colour</dt> 
<dd>Specifies whether the image should be rendered in colour or not. If set to 0 (default) all requests for a colour are mapped to a greyscale. Otherwise the colour requested with &quot;setcolour&quot; or &quot;line&quot; is used. This option is present because most modern laser printers are only black and white. (Default: 0)</dd> 
<dt>eps</dt> 
<dd>Generate an EPS file, rather than a standard PostScript file. If set to 1, no newpage methods will actually create a new page. This option is probably the most useful for generating images to be imported into other applications, such as TeX. (Default: 1)</dd> 
<dt>page</dt> 
<dd>Specifies the initial page number of the (multi page) document. The page number is set with the Adobe DSC comments, and is used nowhere else. It only makes finding your pages easier. See also the &quot;newpage&quot; method. (Default: 1)</dd> 
<dt>coordorigin</dt> 
<dd>Defines the co-ordinate origin for each page produced. Valid arguments are &quot;LeftBottom&quot;, &quot;LeftTop&quot;, &quot;RightBottom&quot; and &quot;RightTop&quot;. The default is &quot;LeftBottom&quot;.</dd> 
<dt>direction</dt> 
<dd>The direction the co-ordinates go from the origin. Values can be &quot;RightUp&quot;, &quot;RightDown&quot;, &quot;LeftUp&quot; and &quot;LeftDown&quot;. The default value is &quot;RightUp&quot;.</dd> 
<dt>reencode</dt> 
<dd>Requests that a font re-encode function be added and that the 13 standard PostScript fonts get re-encoded in the specified encoding. The most popular choice (other than undef) is 'ISOLatin1Encoding' which selects the iso8859-1 encoding and fits most of western Europe, including the Scandinavia. Refer to Adobes Postscript documentation for other encodings. <p>The output file is, by default, re-encoded to ISOLatin1Encoding. To stop this happening, use 'reencode =&gt; undef'. To use the re-encoded font, '-iso' must be appended to the names of the fonts used, e.g. 'Helvetica-iso'.</p> </dd>
</dl> <p>Example:</p>

<pre>    $ref = new PostScript::Simple(landscape =&gt; 1,
                                  eps =&gt; 0,
                                  xsize =&gt; 4,
                                  ysize =&gt; 3,
                                  units =&gt; &quot;in&quot;);
</pre>
<p>Create a document that is 4 by 3 inches and prints landscape on a page. It is not an EPS file, and must therefore use the &quot;newpage&quot; method.</p>

<pre>    $ref = new PostScript::Simple(eps =&gt; 1,
                                  colour =&gt; 1,
                                  xsize =&gt; 12,
                                  ysize =&gt; 12,
                                  units =&gt; &quot;cm&quot;,
                                  reencode =&gt; &quot;ISOLatin1Encoding&quot;);
</pre>
<p>Create a 12 by 12 cm EPS image that is in colour. Note that &quot;&quot;eps =&gt; 1&quot;&quot; did not have to be specified because this is the default. Re-encode the standard fonts into the iso8859-1 encoding, providing all the special characters used in Western Europe. The &quot;newpage&quot; method should not be used.</p> <h2>OBJECT METHODS</h2>
<p>Unless otherwise specified, object methods return 1 for success or 0 in some error condition (e.g. insufficient arguments). Error message text is also drawn on the page.</p>
<dl> 
<dt>&quot;newpage([number])&quot;</dt> 
<dd>Generates a new page on a PostScript file. If specified, &quot;number&quot; gives the number (or name) of the page. This method should not be used for EPS files. <p>The page number is automatically incremented each time this is called without a new page number, or decremented if the current page number is negative.</p> <p>Example:</p>  <pre>    $p-&gt;newpage(1);
    $p-&gt;newpage;
    $p-&gt;newpage(&quot;hello&quot;);
    $p-&gt;newpage(-6);
    $p-&gt;newpage;
    </pre> <p>will generate five pages, numbered: 1, 2, &quot;hello&quot;, -6, -7.</p> </dd> 
<dt>&quot;output(filename)&quot;</dt> 
<dd>Writes the current PostScript out to the file named &quot;filename&quot;. Will destroy any existing file of the same name. <p>Use this method whenever output is required to disk. The current PostScript document in memory is not cleared, and can still be extended.</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Returns the current document. <p>Use this method whenever output is required as a scalar. The current PostScript document in memory is not cleared, and can still be extended.</p> </dd> 
<dt>&quot;geteps&quot;</dt> 
<dd>Returns the current document as a PostScript::Simple::EPS object. Only works if the current document is EPS. <p>This method calls new PostScript::Simple::EPS with all the default options. To change these, call it yourself as below, rather than using this method.</p>  <pre>  $eps = new PostScript::Simple::EPS(source =&gt; $ps-&gt;get);
    </pre> </dd> 
<dt>&quot;setcolour((red, green, blue)|(name))&quot;</dt> 
<dd>Sets the new drawing colour to the RGB values specified in &quot;red&quot;, &quot;green&quot; and &quot;blue&quot;. The values range from 0 to 255. <p>Alternatively, a colour name may be specified. Those currently defined are listed at the top of the PostScript::Simple module in the %pscolours hash and include the standard X-Windows colour names.</p> <p>Example:</p>  <pre>    # set new colour to brown
    $p-&gt;setcolour(200,100,0);
    # set new colour to black
    $p-&gt;setcolour(&quot;black&quot;);
    </pre> </dd> 
<dt>&quot;setcmykcolour(cyan, magenta, yellow, black)&quot;</dt> 
<dd>Sets the new drawing colour to the CMYK values specified in &quot;cyan&quot;, &quot;magenta&quot;, &quot;yellow&quot; and &quot;black&quot;. The values range from 0 to 1. Note that PostScript::Simple does not do any colour management, so the output colour (as also with &quot;setcolour&quot;) may vary according to output device. <p>Example:</p>  <pre>    # set new colour to a shade of blue
    $p-&gt;setcmykcolour(0.1, 0.5, 0, 0.2);
    # set new colour to black
    $p-&gt;setcmykcolour(0, 0, 0, 1);
    # set new colour to a rich black
    $p-&gt;setcmykcolour(0.5, 0.5, 0.5, 1);
    </pre> </dd> 
<dt>&quot;setlinewidth(width)&quot;</dt> 
<dd>Sets the new line width to &quot;width&quot; units. <p>Example:</p>  <pre>    # draw a line 10mm long and 4mm wide
    $p = new PostScript::Simple(units =&gt; &quot;mm&quot;);
    $p-&gt;setlinewidth(4);
    $p-&gt;line(10,10, 20,10);
    </pre> </dd> 
<dt>&quot;line(x1,y1, x2,y2 [,red, green, blue])&quot;</dt> 
<dd>Draws a line from the co-ordinates (x1,x2) to (x2,y2). If values are specified for &quot;red&quot;, &quot;green&quot; and &quot;blue&quot;, then the colour is set before the line is drawn. <p>Example:</p>  <pre>    # set the colour to black
    $p-&gt;setcolour(&quot;black&quot;);
    # draw a line in the current colour (black)
    $p-&gt;line(10,10, 10,20);
    
    # draw a line in red
    $p-&gt;line(20,10, 20,20, 255,0,0);
    # draw another line in red
    $p-&gt;line(30,10, 30,20);
    </pre> </dd> 
<dt>&quot;linextend(x,y)&quot;</dt> 
<dd>Assuming the previous command was &quot;line&quot;, &quot;linextend&quot;, &quot;curve&quot; or &quot;curvextend&quot;, extend that line to include another segment to the co-ordinates (x,y). Behaviour after any other method is unspecified. <p>Example:</p>  <pre>    $p-&gt;line(10,10, 10,20);
    $p-&gt;linextend(20,20);
    $p-&gt;linextend(20,10);
    $p-&gt;linextend(10,10);
    </pre> <p>Notes</p> <p>The &quot;polygon&quot; method may be more appropriate.</p> </dd> 
<dt>&quot;arc([options,] x,y, radius, start_angle, end_angle)&quot;</dt> 
<dd>Draws an arc on the circle of radius &quot;radius&quot; with centre (&quot;x&quot;,&quot;y&quot;). The arc starts at angle &quot;start_angle&quot; and finishes at &quot;end_angle&quot;. Angles are specified in degrees, where 0 is at 3 o'clock, and the direction of travel is anti-clockwise. <p>Any options are passed in a hash reference as the first parameter. The available option is:</p> </dd>
</dl> <dl> 
<dt>filled =&gt; 1</dt> 
<dd>If &quot;filled&quot; is 1 then the arc will be filled in.</dd>
</dl> <p>Example:</p>

<pre>    # semi-circle
    $p-&gt;arc(10, 10, 5, 0, 180);
    # complete filled circle
    $p-&gt;arc({filled=&gt;1}, 30, 30, 10, 0, 360);
</pre> <dl> 
<dt>&quot;polygon([options,] x1,y1, x2,y2, ..., xn,yn)&quot;</dt> 
<dd>The &quot;polygon&quot; method is multi-function, allowing many shapes to be created and manipulated. Polygon draws lines from (x1,y1) to (x2,y2) and then from (x2,y2) to (x3,y3) up to (xn-1,yn-1) to (xn,yn). <p>Any options are passed in a hash reference as the first parameter. The available options are as follows:</p> </dd>
</dl> <dl> 
<dt>rotate =&gt; angle =item rotate =&gt; [angle,x,y]</dt> 
<dd>Rotate the polygon by &quot;angle&quot; degrees anti-clockwise. If x and y are specified then use the co-ordinate (x,y) as the centre of rotation, otherwise use the co-ordinate (x1,y1) from the main polygon.</dd> 
<dt>filled =&gt; 1</dt> 
<dd>If &quot;filled&quot; is 1 then the PostScript output is set to fill the object rather than just draw the lines.</dd> 
<dt>offset =&gt; [x,y]</dt> 
<dd>Displace the object by the vector (x,y).</dd>
</dl> <p>Example:</p>

<pre>    # draw a square with lower left point at (10,10)
    $p-&gt;polygon(10,10, 10,20, 20,20, 20,10, 10,10);
    # draw a filled square with lower left point at (20,20)
    $p-&gt;polygon( {offset =&gt; [10,10], filled =&gt; 1},
                10,10, 10,20, 20,20, 20,10, 10,10);
    # draw a filled square with lower left point at (10,10)
    # rotated 45 degrees (about the point (10,10))
    $p-&gt;polygon( {rotate =&gt; 45, filled =&gt; 1},
                10,10, 10,20, 20,20, 20,10, 10,10);
</pre> <dl> 
<dt>&quot;circle([options,] x,y, r)&quot;</dt> 
<dd>Plot a circle with centre at (x,y) and radius of r. <p>There is only one option.</p> </dd>
</dl> <dl> 
<dt>filled =&gt; 1</dt> 
<dd>If &quot;filled&quot; is 1 then the PostScript output is set to fill the object rather than just draw the lines.</dd>
</dl> <p>Example:</p>

<pre>    $p-&gt;circle(40,40, 20);
    $p-&gt;circle( {filled =&gt; 1}, 62,31, 15);
</pre> <dl> 
<dt>&quot;circletext([options,] x, y, r, a, text)&quot;</dt> 
<dd>Draw text in an arc centered about angle &quot;a&quot; with circle midpoint (&quot;x&quot;,&quot;y&quot;) and radius &quot;r&quot;. <p>There is only one option.</p> </dd>
</dl> <dl> 
<dt>align =&gt; &quot;alignment&quot;</dt> 
<dd>&quot;alignment&quot; can be 'inside' or 'outside'. The default is 'inside'.</dd>
</dl> <p>Example:</p>

<pre>    # outside the radius, centered at 90 degrees from the origin
    $p-&gt;circletext(40, 40, 20, 90, &quot;Hello, Outside World!&quot;);
    # inside the radius centered at 270 degrees from the origin
    $p-&gt;circletext( {align =&gt; &quot;inside&quot;}, 40, 40, 20, 270, &quot;Hello, Inside World!&quot;);
</pre> <dl> 
<dt>&quot;box(x1,y1, x2,y2 [, options])&quot;</dt> 
<dd>Draw a rectangle from lower left co-ordinates (x1,y1) to upper right co-ordinates (y1,y2). <p>Options are:</p> </dd>
</dl> <dl> 
<dt>filled =&gt; 1</dt> 
<dd>If &quot;filled&quot; is 1 then fill the rectangle.</dd>
</dl> <p>Example:</p>

<pre>    $p-&gt;box(10,10, 20,30);
    $p-&gt;box( {filled =&gt; 1}, 10,10, 20,30);
</pre>
<p>Notes</p>
<p>The &quot;polygon&quot; method is far more flexible, but this method is quicker!</p> <dl> 
<dt>&quot;setfont(font, size)&quot;</dt> 
<dd>Set the current font to the PostScript font &quot;font&quot;. Set the size in PostScript points to &quot;size&quot;. <p>Notes</p> <p>This method must be called on every page before the &quot;text&quot; method is used.</p> </dd> 
<dt>&quot;text([options,] x,y, string)&quot;</dt> 
<dd>Plot text on the current page with the lower left co-ordinates at (x,y) and using the current font. The text is specified in &quot;string&quot;. <p>Options are:</p> </dd>
</dl> <dl> 
<dt>align =&gt; &quot;alignment&quot;</dt> 
<dd>alignment can be 'left', 'centre' or 'right'. The default is 'left'.</dd> 
<dt>rotate =&gt; angle</dt> 
<dd>&quot;rotate&quot; degrees of rotation, defaults to 0 (i.e. no rotation). The angle to rotate the text, in degrees. Centres about (x,y) and rotates clockwise. (?). Default 0 degrees.</dd>
</dl> <p>Example:</p>

<pre>    $p-&gt;setfont(&quot;Times-Roman&quot;, 12);
    $p-&gt;text(40,40, &quot;The frog sat on the leaf in the pond.&quot;);
    $p-&gt;text( {align =&gt; 'centre'}, 140,40, &quot;This is centered.&quot;);
    $p-&gt;text( {rotate =&gt; 90}, 140,40, &quot;This is rotated.&quot;);
    $p-&gt;text( {rotate =&gt; 90, align =&gt; 'centre'}, 140,40, &quot;This is both.&quot;);
</pre> <dl> 
<dt>curve( x1, y1, x2, y2, x3, y3, x4, y4 )</dt> 
<dd>Create a curve from (x1, y1) to (x4, y4). (x2, y2) and (x3, y3) are the control points for the start- and end-points respectively.</dd> 
<dt>curvextend( x1, y1, x2, y2, x3, y3 )</dt> 
<dd>Assuming the previous command was &quot;line&quot;, &quot;linextend&quot;, &quot;curve&quot; or &quot;curvextend&quot;, extend that path with another curve segment to the co-ordinates (x3, y3). (x1, y1) and (x2, y2) are the control points. Behaviour after any other method is unspecified.</dd> 
<dt>newpath</dt> 
<dd>This method is used internally to begin a new drawing path - you should generally NEVER use it.</dd> 
<dt>moveto( x, y )</dt> 
<dd>This method is used internally to move the cursor to a new point at (x, y) - you will generally NEVER use this method.</dd> 
<dt>&quot;importepsfile([options,] filename, x1,y1, x2,y2)&quot;</dt> 
<dd>Imports an EPS file and scales/translates its bounding box to fill the area defined by lower left co-ordinates (x1,y1) and upper right co-ordinates (x2,y2). By default, if the co-ordinates have a different aspect ratio from the bounding box, the scaling is constrained on the greater dimension to keep the EPS fully inside the area. <p>Options are:</p> </dd>
</dl> <dl> 
<dt>overlap =&gt; 1</dt> 
<dd>If &quot;overlap&quot; is 1 then the scaling is calculated on the lesser dimension and the EPS can overlap the area.</dd> 
<dt>stretch =&gt; 1</dt> 
<dd>If &quot;stretch&quot; is 1 then fill the entire area, ignoring the aspect ratio. This option overrides &quot;overlap&quot; if both are given.</dd>
</dl> <p>Example:</p>

<pre>    # Assume smiley.eps is a round smiley face in a square bounding box
    # Scale it to a (10,10)(20,20) box
    $p-&gt;importepsfile(&quot;smiley.eps&quot;, 10,10, 20,20);
    # Keeps aspect ratio, constrained to smallest fit
    $p-&gt;importepsfile(&quot;smiley.eps&quot;, 10,10, 30,20);
    # Keeps aspect ratio, allowed to overlap for largest fit
    $p-&gt;importepsfile( {overlap =&gt; 1}, &quot;smiley.eps&quot;, 10,10, 30,20);
    # Aspect ratio is changed to give exact fit
    $p-&gt;importepsfile( {stretch =&gt; 1}, &quot;smiley.eps&quot;, 10,10, 30,20);
</pre> <dl> 
<dt>&quot;importeps(filename, x,y)&quot;</dt> 
<dd>Imports a PostScript::Simple::EPS object into the current document at position &quot;(x,y)&quot;. <p>Example:</p>  <pre>    use PostScript::Simple;
    
    # create a new PostScript object
    $p = new PostScript::Simple(papersize =&gt; &quot;A4&quot;,
                                colour =&gt; 1,
                                units =&gt; &quot;in&quot;);
    
    # create a new page
    $p-&gt;newpage;
    
    # create an eps object
    $e = new PostScript::Simple::EPS(file =&gt; &quot;test.eps&quot;);
    $e-&gt;rotate(90);
    $e-&gt;scale(0.5);
    # add eps to the current page
    $p-&gt;importeps($e, 10,50);
    </pre> </dd> 
<dt>&quot;err()&quot;</dt> 
<dd>Returns the last error generated. <p>Example:</p>  <pre>  unless ($ps-&gt;setcolour(&quot;purplewithyellowspots&quot;)) {
    print $ps-&gt;err();
  }
  # prints &quot;bad colour name 'purplewithyellowspots'&quot;;
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Some current functionality may not be as expected, and/or may not work correctly. That's the fun with using code in development!</p> <h2>AUTHOR</h2>
<p>The PostScript::Simple module was created by Matthew Newton, with ideas and suggestions from Mark Withall and many other people from around the world. Thanks!</p>
<p>Please see the README file in the distribution for more information about contributors.</p>
<p>Copyright (C) 2002-2014 Matthew C. Newton</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details, available at http://www.gnu.org/licenses/gpl.html.</p> <h2>SEE ALSO</h2>
<p>PostScript::Simple::EPS</p>
