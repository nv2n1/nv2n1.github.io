---
title: "Imager::Draw(3)"
name: "imager-draw"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-draw/"
description: "Imager::Draw – Draw primitives to images"
---

<p>Imager::Draw – Draw primitives to images</p> <h2>SYNOPSIS</h2>
<pre><code>  use Imager;
  use Imager::Fill;
  $img = ...;
  $blue = Imager::Color-&gt;new( 0, 0, 255 );
  $fill = Imager::Fill-&gt;new(hatch=&gt;'stipple');
  $img-&gt;line(color=&gt;$blue, x1=&gt;10, x2=&gt;100,
                           y1=&gt;20, y2=&gt;50, aa=&gt;1, endp=&gt;1 );
  $img-&gt;polyline(points=&gt;[[$x0,$y0], [$x1,$y1], [$x2,$y2]],
                 color=&gt;$blue);
  $img-&gt;polyline(x=&gt;[$x0,$x1,$x2], y=&gt;[$y0,$y1,$y2], aa=&gt;1);
  $img-&gt;box(color=&gt; $blue, xmin=&gt; 10, ymin=&gt;30,
                           xmax=&gt;200, ymax=&gt;300, filled=&gt;1);
  $img-&gt;box(fill=&gt;$fill);
  $img-&gt;arc(color=&gt;$blue, r=&gt;20, x=&gt;200, y=&gt;100,
            d1=&gt;10, d2=&gt;20 );
  $img-&gt;circle(color=&gt;$blue, r=&gt;50, x=&gt;200, y=&gt;100);
  $img-&gt;polygon(points=&gt;[[$x0,$y0], [$x1,$y1], [$x2,$y2]], 
                color=&gt;$blue);
  $img-&gt;polygon(x=&gt;[$x0,$x1,$x2], y=&gt;[$y0,$y1,$y2]);
  
  $img-&gt;flood_fill(x=&gt;50, y=&gt;50, color=&gt;$color);
  $img-&gt;setpixel(x=&gt;50, y=&gt;70, color=&gt;$color);
  $img-&gt;setpixel(x=&gt;[ 50, 60, 70 ], y=&gt;[20, 30, 40], color=&gt;$color);
  my $color = $img-&gt;getpixel(x=&gt;50, y=&gt;70);
  my @colors = $img-&gt;getpixel(x=&gt;[ 50, 60, 70 ], y=&gt;[20, 30, 40]);
  # drawing text
  my $font = Imager::Font-&gt;new(...) or die;
  $img-&gt;string(x =&gt; 50, y =&gt; 70,
               font =&gt; $font,
               string =&gt; "Hello, World!",
               color =&gt; 'red',
               size =&gt; 30,
               aa =&gt; 1);
  # bottom right-hand corner of the image
  $img-&gt;align_string(x =&gt; $img-&gt;getwidth() - 1,
                     y =&gt; $img-&gt;getheight() - 1,
                     halign =&gt; 'right',
                     valign =&gt; 'bottom',
                     string =&gt; 'Imager',
                     font =&gt; $font,
                     size =&gt; 12);
  # low-level functions
  my @colors = $img-&gt;getscanline(y=&gt;50, x=&gt;10, width=&gt;20);
  
  $img-&gt;setscanline(y=&gt;60, x=&gt;20, pixels=&gt;\@colors);
  my @samples = $img-&gt;getsamples(y=&gt;50, x=&gt;10, width=&gt;20, 
                                 channels=&gt;[ 2, 0 ]);</code></pre><h2>DESCRIPTION</h2>
<p>It is possible to draw with graphics primitives onto images. Such primitives include boxes, arcs, circles, polygons and lines. The coordinate system in Imager has the origin &quot;(0,0)&quot; in the upper left corner of an image with co-ordinates increasing to the right and bottom. For non anti-aliasing operation all coordinates are rounded towards the nearest integer. For anti-aliased operations floating point coordinates are used.</p>
<p>Drawing is assumed to take place in a coordinate system of infinite resolution. This is the typical convention and really only matters when it is necessary to check for off-by-one cases. Typically it's useful to think of &quot;(10, 20)&quot; as &quot;(10.00, 20.00)&quot; and consider the consequences.</p> <h3>Color Parameters</h3>
<p>The &quot;color&quot; parameter for any of the drawing methods can be an Imager::Color object, a simple scalar that Imager::Color can understand, a hashref of parameters that Imager::Color-&gt;new understands, or an arrayref of red, green, blue values, for example:</p>

<pre>  $image-&gt;box(..., color=&gt;'red');
  $image-&gt;line(..., color=&gt;'#FF0000');
  $image-&gt;flood_fill(..., color=&gt;[ 255, 0, 255 ]);
</pre>
<p>While supplying colors as names, array references or CSS color specifiers is convenient, for maximum performance you should supply the color as an Imager::Color object:</p>

<pre>  my @colors = map Imager::Color-&gt;new($_), qw/red green blue/
  for my $i (1..1000) {
    $image-&gt;box(..., color =&gt; $colors[rand @colors]);
  }
</pre> <h3>Fill Parameters</h3>
<p>All filled primitives, i.e. arc(), box(), circle(), polygon() and the flood_fill() method can take a &quot;fill&quot; parameter instead of a &quot;color&quot; parameter which can either be an Imager::Fill object, or a reference to a hash containing the parameters used to create the fill, for example:</p>

<pre>  $image-&gt;box(..., fill=&gt;{ hatch =&gt; 'check1x1' });
  my $fillimage = Imager-&gt;new;
  $fillimage-&gt;read(file=&gt;$somefile) or die;
  $image-&gt;flood_fill(..., fill=&gt;{ image=&gt;$fillimage });
</pre>
<p>Currently you can create opaque or transparent plain color fills, hatched fills, image based fills and fountain fills. See Imager::Fill for more information.</p> <h3>Polygon Fill Modes</h3>
<p>When filling a polygon that overlaps itself, or when filling several polygons with <b>polypolygon()</b> that overlap each other, you can supply a &quot;mode&quot; parameter that controls how the overlap is resolved. This can have one of two possible values:</p>
<ul> <li>&quot;evenodd&quot; - if areas overlap an odd number of times, they are filled, and are otherwise unfilled. This is the default and the historical Imager polygon fill mode.</li> <li>&quot;nonzero&quot; - areas that have an unbalanced clockwise and anti-clockwise boundary are filled. This is the same as &quot;WindingRule&quot; for X and &quot;WINDING&quot; for Win32 GDI.</li>
</ul>
<p>&quot;nonzero&quot; allows polygons to overlap, either with itself, or with another polygon in the same <b>polypolygon()</b> call, without producing unfilled area in the overlap, and also allows areas to be cut out of the area by specifying the points making up a cut-out in the opposite order.</p> <h3>List of primitives</h3>
<dl> 
<dt><b>line()</b></dt> 
<dd> <pre>  $img-&gt;line(color=&gt;$green, x1=&gt;10, x2=&gt;100,
                            y1=&gt;20, y2=&gt;50, aa=&gt;1, endp=&gt;1 );
    </pre>  <p>Draws a line from (x1,y1) to (x2,y2). The endpoint (x2,y2) is drawn by default. If &quot;endp&quot; of 0 is specified then the endpoint will not be drawn. If &quot;aa&quot; is set then the line will be drawn anti-aliased. The &quot;antialias&quot; parameter is still available for backwards compatibility.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;x1&quot;, &quot;y1&quot; - starting point of the line. Required.</li> <li>&quot;x2&quot;, &quot;y2&quot; - end point of the line. Required.</li> <li>&quot;color&quot; - the color of the line. See &quot;Color Parameters&quot;. Default: black.</li> <li>&quot;endp&quot; - if zero the end point of the line is not drawn. Default: 1 - the end point is drawn. This is useful to set to 0 when drawing a series of connected lines.</li> <li>&quot;aa&quot; - if true the line is drawn anti-aliased. Default: 0.</li>
</ul> 
<dl> 
<dt><b>polyline()</b></dt> 
<dd> <pre>  $img-&gt;polyline(points=&gt;[[$x0,$y0],[$x1,$y1],[$x2,$y2]],color=&gt;$red);
  $img-&gt;polyline(x=&gt;[$x0,$x1,$x2], y=&gt;[$y0,$y1,$y2], aa=&gt;1);
    </pre>  <p>&quot;polyline&quot; is used to draw multiple lines between a series of points. The point set can either be specified as an arrayref to an array of array references (where each such array represents a point). The other way is to specify two array references.</p> <p>The &quot;antialias&quot; parameter is still available for backwards compatibility.</p> </dd>
</dl> <ul> <li>points - a reference to an array of references to arrays containing the co-ordinates of the points in the line, for example:  <pre>  my @points = ( [ 0, 0 ], [ 100, 0 ], [ 100, 100 ], [ 0, 100 ] );
  $img-&gt;polyline(points =&gt; \@points);
    </pre> </li> <li>x, y - each is an array of x or y ordinates. This is an alternative to supplying the &quot;points&quot; parameter.  <pre>  # same as the above points example
  my @x = ( 0, 100, 100, 0 );
  my @y = ( 0, 0, 100, 100 );
  $img-&gt;polyline(x =&gt; \@x, y =&gt; \@y);
    </pre> </li> <li>&quot;color&quot; - the color of the line. See &quot;Color Parameters&quot;. Default: black.</li> <li>&quot;aa&quot; - if true the line is drawn anti-aliased. Default: 0. Can also be supplied as &quot;antialias&quot; for backward compatibility.</li>
</ul> 
<dl> 
<dt><b>box()</b></dt> 
<dd> <pre>  $blue = Imager::Color-&gt;new( 0, 0, 255 );
  $img-&gt;box(color =&gt; $blue, xmin=&gt;10, ymin=&gt;30, xmax=&gt;200, ymax=&gt;300, 
            filled=&gt;1);
    </pre>  <p>If any of the edges of the box are omitted it will snap to the outer edge of the image in that direction. If &quot;filled&quot; is omitted the box is drawn as an outline. Instead of a color it is possible to use a &quot;fill&quot; pattern:</p>  <pre>  $fill = Imager::Fill-&gt;new(hatch=&gt;'stipple');
  $img-&gt;box(fill=&gt;$fill);  # fill entire image with a given fill pattern
  $img-&gt;box(xmin=&gt;10, ymin=&gt;30, xmax=&gt;150, ymax=&gt;60,
            fill =&gt; { hatch=&gt;'cross2' });
    </pre> <p>Also if a color is omitted a color with (255,255,255,255) is used instead. [NOTE: This may change to use &quot;$img-&gt;fgcolor()&quot; in the future].</p> <p>Box does not support fractional coordinates yet.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;xmin&quot; - left side of the box. Default: 0 (left edge of the image)</li> <li>&quot;ymin&quot; - top side of the box. Default: 0 (top edge of the image)</li> <li>&quot;xmax&quot; - right side of the box. Default: &quot;$img-&gt;getwidth-1&quot;. (right edge of the image)</li> <li>&quot;ymax&quot; - bottom side of the box. Default: &quot;$img-&gt;getheight-1&quot;. (bottom edge of the image) <p>Note: &quot;xmax&quot; and &quot;ymax&quot; are <i>inclusive</i> - the number of pixels drawn for a filled box is &quot;(xmax-xmin+1) * (ymax-ymin+1)&quot;.</p> </li> <li>&quot;box&quot; - a reference to an array of (left, top, right, bottom) co-ordinates. This is an alternative to supplying &quot;xmin&quot;, &quot;ymin&quot;, &quot;xmax&quot;, &quot;ymax&quot; and overrides their values.</li> <li>&quot;color&quot; - the color of the line. See &quot;Color Parameters&quot;. Default: white. This is ignored if the filled parameter</li> <li>&quot;filled&quot; - if non-zero the box is filled with <i>color</i> instead of outlined. Default: an outline is drawn.</li> <li>&quot;fill&quot; - the fill for the box. If this is supplied then the box will be filled. See &quot;Fill Parameters&quot;.</li>
</ul> 
<dl> 
<dt><b>arc()</b></dt> 
<dd> <pre>  $img-&gt;arc(color=&gt;$red, r=&gt;20, x=&gt;200, y=&gt;100, d1=&gt;10, d2=&gt;20 );
    </pre> <p>This creates a filled red arc with a 'center' at (200, 100) and spans 10 degrees and the slice has a radius of 20.</p> <p>It's also possible to supply a &quot;fill&quot; parameter.</p> <p>To draw just an arc outline - just the curve, not the radius lines, set filled to 0:</p> <p>Parameters:</p>  <pre>  $img-&gt;arc(color=&gt;$red, r=&gt;20, x=&gt;200, y=&gt;100, d1=&gt;10, d2=&gt;20, filled=&gt;0 );
    </pre> </dd>
</dl> <ul> <li>&quot;x&quot;, &quot;y&quot; - center of the filled arc. Default: center of the image.</li> <li>&quot;r&quot; - radius of the arc. Default: 1/3 of min(image height, image width).</li> <li>&quot;d1&quot; - starting angle of the arc, in degrees. Default: 0</li> <li>&quot;d2&quot; - ending angle of the arc, in degrees. Default: 361.</li> <li>&quot;color&quot; - the color of the filled arc. See &quot;Color Parameters&quot;. Default: white. Overridden by &quot;fill&quot;.</li> <li>&quot;fill&quot; - the fill for the filled arc. See &quot;Fill Parameters&quot;</li> <li>&quot;aa&quot; - if true the filled arc is drawn anti-aliased. Default: false. <p>Anti-aliased <b>arc()</b> is experimental for now, I'm not entirely happy with the results in some cases.</p> </li> <li>&quot;filled&quot; - set to 0 to draw only an outline.</li>
</ul> 
<pre>  # arc going through angle zero:
  $img-&gt;arc(d1=&gt;320, d2=&gt;40, x=&gt;100, y=&gt;100, r=&gt;50, color=&gt;'blue');
  # complex fill arc
  $img-&gt;arc(d1=&gt;135, d2=&gt;45, x=&gt;100, y=&gt;150, r=&gt;50, 
            fill=&gt;{ solid=&gt;'red', combine=&gt;'diff' });
  # draw an anti-aliased circle outline
  $img-&gt;arc(x =&gt; 100, y =&gt; 150, r =&gt; 150, filled =&gt; 0, 
            color =&gt; '#F00', aa =&gt; 1);
  # draw an anti-aliased arc
  $img-&gt;arc(x =&gt; 100, y =&gt; 150, r =&gt; 90, filled =&gt; 0,
            color =&gt; '#0f0', aa =&gt; 1, d1 =&gt; 90, d2 =&gt; 180);
</pre> <dl> 
<dt><b>circle()</b></dt> 
<dd> <pre>  $img-&gt;circle(color=&gt;$green, r=&gt;50, x=&gt;200, y=&gt;100, aa=&gt;1, filled=&gt;1);
    </pre> <p>This creates an anti-aliased green circle with its center at (200, 100) and has a radius of 50. It's also possible to supply a &quot;fill&quot; parameter instead of a color parameter.</p>  <pre>  $img-&gt;circle(r =&gt; 50, x=&gt; 150, y =&gt; 150, fill=&gt;{ hatch =&gt; 'stipple' });
    </pre> <p>To draw a circular outline, set &quot;filled&quot; to 0:</p>  <pre>  $img-&gt;circle(color=&gt;$green, r=&gt;50, x=&gt;200, y=&gt;100, aa=&gt;1, filled=&gt;0);
    </pre> </dd>
</dl> <ul> <li>&quot;x&quot;, &quot;y&quot; - center of the filled circle. Default: center of the image.</li> <li>&quot;r&quot; - radius of the circle. Default: 1/3 of min(image height, image width).</li> <li>&quot;color&quot; - the color of the filled circle. See &quot;Color Parameters&quot;. Default: white. Overridden by &quot;fill&quot;.</li> <li>&quot;fill&quot; - the fill for the filled circle. See &quot;Fill Parameters&quot;</li> <li>&quot;aa&quot; - if true the filled circle is drawn anti-aliased. Default: false.</li> <li>&quot;filled&quot; - set to 0 to just draw an outline.</li>
</ul> 
<dl> 
<dt><b>polygon()</b></dt> 
<dd> <pre>  $img-&gt;polygon(points=&gt;[[$x0,$y0],[$x1,$y1],[$x2,$y2]],color=&gt;$red);
  $img-&gt;polygon(x=&gt;[$x0,$x1,$x2], y=&gt;[$y0,$y1,$y2], fill=&gt;$fill);
    </pre> <p>Polygon is used to draw a filled polygon. Currently the polygon is always drawn anti-aliased, although that will change in the future. Like other anti-aliased drawing functions its coordinates can be specified with floating point values. As with other filled shapes it's possible to use a &quot;fill&quot; instead of a color.</p> </dd>
</dl> <ul> <li>&quot;points&quot; - a reference to an array of references to arrays containing the co-ordinates of the points in the line, for example:  <pre>  my @points = ( [ 0, 0 ], [ 100, 0 ], [ 100, 100 ], [ 0, 100 ] );
  $img-&gt;polygon(points =&gt; \@points);
    </pre> </li> <li>&quot;x&quot;, &quot;y&quot; - each is an array of x or y ordinates. This is an alternative to supplying the &quot;points&quot; parameter.  <pre>  # same as the above points example
  my @x = ( 0, 100, 100, 0 );
  my @y = ( 0, 0, 100, 100 );
  $img-&gt;polygon(x =&gt; \@x, y =&gt; \@y);
    </pre> </li> <li>&quot;color&quot; - the color of the filled polygon. See &quot;Color Parameters&quot;. Default: black. Overridden by &quot;fill&quot;.</li> <li>&quot;fill&quot; - the fill for the filled circle. See &quot;Fill Parameters&quot;</li> <li>&quot;mode&quot; - fill mode for the polygon. See &quot;Polygon Fill Modes&quot;</li>
</ul> <p>Note: the points specified are as offsets from the top-left of the image, <i>not</i> as pixel locations. This means that:</p>

<pre>  $img-&gt;polygon(points =&gt; [ [ 0, 0 ], [ 1, 0 ], [ 1, 1 ], [ 0, 1 ] ]);
</pre>
<p>fills only a single pixel at &quot;(0, 0)&quot;, not four.</p> <dl> 
<dt><b>polypolygon()</b></dt> 
<dd> <pre>  $img-&gt;polypolygon(points =&gt; $points, color =&gt; $color);
    </pre> <p>Draw multiple polygons, either filled or unfilled.</p> </dd>
</dl> <ul> <li>&quot;points&quot; - is an array reference containing polygon definitions, each polygon definition is a reference to an array containing two arrays, one each for the &quot;x&quot; and &quot;y&quot; co-ordinates.</li> <li>&quot;filled&quot; - if true, fill the polygons with the color defined by &quot;color&quot;.</li> <li>&quot;color&quot; - the color to draw the polygons with if &quot;fill&quot; is not supplied.</li> <li>&quot;fill&quot; - fill the polygons with this fill if supplied.</li> <li>&quot;mode&quot; - fill mode for the polygon. See &quot;Polygon Fill Modes&quot;</li>
</ul> <p>Note: the points specified are as offsets from the top-left of the image, <i>not</i> as pixel locations. This means that:</p>

<pre>  $img-&gt;polypolygon(points =&gt; [ [ [ 0, 1, 1, 0 ], [ 0, 0, 1, 1 ] ] ],
                    filled =&gt; 1);
</pre>
<p>fills only a single pixel at &quot;(0, 0)&quot;, not four.</p> <dl> 
<dt><b>flood_fill()</b></dt> 
<dd> <p>You can fill a region that all has the same color using the <b>flood_fill()</b> method, for example:</p>  <pre>  $img-&gt;flood_fill(x=&gt;50, y=&gt;50, color=&gt;$color);
    </pre> <p>will fill all regions the same color connected to the point (50, 50).</p> <p>Alternatively you can fill a region limited by a given border color:</p>  <pre>  # stop at the red border
  $im-&gt;flood_fill(x=&gt;50, y=&gt;50, color=&gt;$color, border=&gt;&quot;red&quot;);
    </pre> <p>You can also fill with a complex fill:</p>  <pre>  $img-&gt;flood_fill(x=&gt;50, y=&gt;50, fill=&gt;{ hatch=&gt;'cross1x1' });
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;x&quot;, &quot;y&quot; - the start point of the fill.</li> <li>&quot;color&quot; - the color of the filled area. See &quot;Color Parameters&quot;. Default: white. Overridden by &quot;fill&quot;.</li> <li>&quot;fill&quot; - the fill for the filled area. See &quot;Fill Parameters&quot;</li> <li>&quot;border&quot; - the border color of the region to be filled. If this parameter is supplied <b>flood_fill()</b> will stop when it finds this color. If this is not supplied then a normal fill is done. &quot;border&quot; can be supplied as a &quot;Color Parameters&quot;.</li>
</ul> 
<dl> 
<dt><b>setpixel()</b></dt> 
<dd> <pre>  $img-&gt;setpixel(x=&gt;50, y=&gt;70, color=&gt;$color);
  $img-&gt;setpixel(x=&gt;[ 50, 60, 70 ], y=&gt;[20, 30, 40], color=&gt;$color);
    </pre> <p><b>setpixel()</b> is used to set one or more individual pixels.</p> <p>You can supply a single set of co-ordinates as scalar &quot;x&quot; and &quot;y&quot; parameters, or set either to an arrayref of ordinates.</p> <p>If one array is shorter than another the final value in the shorter will be duplicated until they match in length.</p> <p>If only one of &quot;x&quot; or &quot;y&quot; is an array reference then <b>setpixel()</b> will behave as if the non-reference value were an array reference containing only that value.</p> <p>eg.</p>  <pre>  my $count = $img-&gt;setpixel(x =&gt; 1, y =&gt; [ 0 .. 3 ], color =&gt; $color);
    </pre> <p>behaves like:</p>  <pre>  my $count = $img-&gt;setpixel(x =&gt; [ 1 ], y =&gt; [ 0 .. 3 ], color =&gt; $color);
    </pre> <p>and since the final element in the shorter array is duplicated, this behaves like:</p>  <pre>  my $count = $img-&gt;setpixel(x =&gt; [ 1, 1, 1, 1 ], y =&gt; [ 0 .. 3 ],
                             color =&gt; $color);
    </pre> <p>To set an entire or partial row of pixels in one call, consider the &quot;<b>setscanline()</b>&quot; in Imager::Draw or &quot;<b>setsamples()</b>&quot; in Imager::Draw methods.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>x, y - either integers giving the co-ordinates of the pixel to set or array references containing a set of pixels to be set.</li> <li>color - the color of the pixels drawn. See &quot;Color Parameters&quot;. Default: white.</li>
</ul> <p>Returns the number of pixels drawn, if no pixels were drawn, but none of the errors below occur, returns &quot;0 but true&quot;.</p>
<p>For other errors, <b>setpixel()</b> returns an empty list and sets <b>errstr()</b>.</p>
<p>Possible errors conditions include:</p>
<ul> <li>the image supplied is empty</li> <li>a reference to an empty array was supplied for &quot;x&quot; or &quot;y&quot;</li> <li>&quot;x&quot; or &quot;y&quot; wasn't supplied</li> <li>&quot;color&quot; isn't a valid color, and can't be converted to a color.</li>
</ul> 
<dl> 
<dt><b>getpixel()</b></dt> 
<dd> <pre>  my $color = $img-&gt;getpixel(x=&gt;50, y=&gt;70); my @colors =
  $img-&gt;getpixel(x=&gt;[ 50, 60, 70 ], y=&gt;[20, 30, 40]); my $colors_ref =
  $img-&gt;getpixel(x=&gt;[ 50, 60, 70 ], y=&gt;[20, 30, 40]);
    </pre> <p><b>getpixel()</b> is used to retrieve one or more individual pixels.</p> <p>You can supply a single set of co-ordinates as scalar &quot;x&quot; and &quot;y&quot; parameters, or set each to an arrayref of ordinates.</p> <p>If one array is shorter than another the final value in the shorter will be duplicated until they match in length.</p> <p>If only one of &quot;x&quot; or &quot;y&quot; is an array reference then <b>getpixel()</b> will behave as if the non-reference value were an array reference containing only that value.</p> <p>eg.</p>  <pre>  my @colors = $img-&gt;getpixel(x =&gt; 0, y =&gt; [ 0 .. 3 ]);
    </pre> <p>behaves like:</p>  <pre>  my @colors = $img-&gt;getpixel(x =&gt; [ 0 ], y =&gt; [ 0 .. 3 ]);
    </pre> <p>and since the final element in the shorter array is duplicated, this behaves like:</p>  <pre>  my @colors = $img-&gt;getpixel(x =&gt; [ 0, 0, 0, 0 ], y =&gt; [ 0 .. 3 ]);
    </pre> <p>To receive floating point colors from <b>getpixel()</b>, set the &quot;type&quot; parameter to 'float'.</p> <p>To retrieve an entire or partial row of pixels, or pixel data, in one call, consider the &quot;<b>getscanline()</b>&quot; in Imager::Draw or &quot;<b>getsamples()</b>&quot; in Imager::Draw methods.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;x&quot;, &quot;y&quot; - either integers giving the co-ordinates of the pixel to set or array references containing a set of pixels to be set.</li> <li>&quot;type&quot; - the type of color object to return, either '8bit' for Imager::Color objects or 'float' for Imager::Color::Float objects. Default: '8bit'.</li>
</ul> <p>When called with an array reference for either or &quot;x&quot; or &quot;y&quot;, <b>getpixel()</b> will return a list of colors in list context, and an arrayref in scalar context.</p>
<p>If a supplied co-ordinate is outside the image then &quot;undef&quot; is returned for the pixel.</p>
<p>Each color is returned as an Imager::Color object or as an Imager::Color::Float object if &quot;type&quot; is set to &quot;float&quot;.</p>
<p>Possible errors conditions include:</p>
<ul> <li>the image supplied is empty</li> <li>a reference to an empty array was supplied for &quot;x&quot; or &quot;y&quot;</li> <li>&quot;x&quot; or &quot;y&quot; wasn't supplied</li> <li>&quot;type&quot; isn't a valid value.</li>
</ul> <p>For any of these errors <b>getpixel()</b> returns an empty list.</p> <dl> 
<dt><b>string()</b></dt> 
<dd> <pre>  my $font = Imager::Font-&gt;new(file=&gt;&quot;foo.ttf&quot;);
  $img-&gt;string(x =&gt; 50, y =&gt; 70,
               string =&gt; &quot;Hello, World!&quot;,
               font =&gt; $font,
               size =&gt; 30,
               aa =&gt; 1,
               color =&gt; 'white');
    </pre> <p>Draws text on the image.</p> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;x&quot;, &quot;y&quot; - the point to draw the text from. If &quot;align&quot; is 0 this is the top left of the string. If &quot;align&quot; is 1 (the default) then this is the left of the string on the baseline. Required.</li> <li>&quot;string&quot; - the text to draw. Required unless you supply the &quot;text&quot; parameter.</li> <li>&quot;font&quot; - an Imager::Font object representing the font to draw the text with. Required.</li> <li>&quot;aa&quot; - if non-zero the output will be anti-aliased. Default: the value set in Imager::Font-&gt;<b>new()</b> or 0 if not set.</li> <li>&quot;align&quot; - if non-zero the point supplied in (x,y) will be on the base-line, if zero then (x,y) will be at the top-left of the string. <p>i.e. if drawing the string &quot;yA&quot; and align is 0 the point (x,y) will aligned with the top of the A. If align is 1 (the default) it will be aligned with the baseline of the font, typically bottom of the A, depending on the font used.</p> <p>Default: the value set in Imager::Font-&gt;new, or 1 if not set.</p> </li> <li>&quot;channel&quot; - if present, the text will be written to the specified channel of the image and the color parameter will be ignore.</li> <li>&quot;color&quot; - the color to draw the text in. Default: the color supplied to Imager::Font-&gt;new, or red if none.</li> <li>&quot;size&quot; - the point size to draw the text at. Default: the size supplied to Imager::Font-&gt;new, or 15.</li> <li>&quot;sizew&quot; - the width scaling to draw the text at. Default: the value of &quot;size&quot;.</li> <li>&quot;utf8&quot; - for drivers that support it, treat the string as UTF-8 encoded. For versions of perl that support Unicode (5.6 and later), this will be enabled automatically if the &quot;string&quot; parameter is already a UTF-8 string. See &quot;UTF-8&quot; in Imager::Font for more information.</li> <li>&quot;vlayout&quot; - for drivers that support it, draw the text vertically. Note: I haven't found a font that has the appropriate metrics yet.</li> <li>&quot;text&quot; - alias for the &quot;string&quot; parameter.</li>
</ul> <p>On error, <b>string()</b> returns false and you can use $img-&gt;errstr to get the reason for the error.</p> <dl> 
<dt><b>align_string()</b></dt> 
<dd>Draws text aligned around a point on the image.  <pre>  # &quot;Hello&quot; centered at 100, 100 in the image.
  my ($left, $top, $right, $bottom) = 
    $img-&gt;align_string(string=&gt;&quot;Hello&quot;,
                       x=&gt;100, y=&gt;100, 
                       halign=&gt;'center', valign=&gt;'center', 
                       font=&gt;$font);
    </pre> <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;x&quot;, &quot;y&quot; - the point to draw the text from. If &quot;align&quot; is 0 this is the top left of the string. If &quot;align&quot; is 1 (the default) then this is the left of the string on the baseline. Required.</li> <li>&quot;string&quot; - the text to draw. Required unless you supply the &quot;text&quot; parameter.</li> <li>&quot;font&quot; - an Imager::Font object representing the font to draw the text with. Required.</li> <li>&quot;aa&quot; - if non-zero the output will be anti-aliased</li> <li>&quot;valign&quot; - vertical alignment of the text against (x,y)</li>
</ul> <ul> <li>&quot;top&quot; - Point is at the top of the text.</li> <li>&quot;bottom&quot; - Point is at the bottom of the text.</li> <li>&quot;baseline&quot; - Point is on the baseline of the text. This is the default.</li> <li>&quot;center&quot; - Point is vertically centered within the text.</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;halign&quot; - horizontal alignment of the text against (x,y)</dd>
</dl> <ul> <li>&quot;left&quot; - The point is at the left of the text. This is the default.</li> <li>&quot;start&quot; - The point is at the start point of the text.</li> <li>&quot;center&quot; - The point is horizontally centered within the text.</li> <li>&quot;right&quot; - The point is at the right end of the text.</li> <li>&quot;end&quot; - The point is at the end point of the text.</li>
</ul> 
<ul> <li>&quot;channel&quot; - if present, the text will be written to the specified channel of the image and the color parameter will be ignore.</li> <li>&quot;color&quot; - the color to draw the text in. Default: the color supplied to Imager::Font-&gt;new, or red if none.</li> <li>&quot;size&quot; - the point size to draw the text at. Default: the size supplied to Imager::Font-&gt;new, or 15.</li> <li>&quot;sizew&quot; - the width scaling to draw the text at. Default: the value of &quot;size&quot;.</li> <li>&quot;utf8&quot; - for drivers that support it, treat the string as UTF-8 encoded. For versions of perl that support Unicode (5.6 and later), this will be enabled automatically if the &quot;string&quot; parameter is already a UTF-8 string. See &quot;UTF-8&quot; in Imager::Font for more information.</li> <li>&quot;vlayout&quot; - for drivers that support it, draw the text vertically. Note: I haven't found a font that has the appropriate metrics yet.</li> <li>&quot;text&quot; - alias for the &quot;string&quot; parameter.</li>
</ul> <p>On success returns a list of bounds of the drawn text, in the order left, top, right, bottom.</p>
<p>On error, <b>align_string()</b> returns an empty list and you can use &quot;$img-&gt;errstr&quot; to get the reason for the error.</p> <dl> 
<dt><b>setscanline()</b></dt> 
<dd>Set all or part of a horizontal line of pixels to an image. This method is most useful in conjunction with &quot;<b>getscanline()</b>&quot;. <p>The parameters you can pass are:</p> </dd>
</dl> <ul> <li>&quot;y&quot; - vertical position of the scan line. This parameter is required.</li> <li>&quot;x&quot; - position to start on the scan line. Default: 0</li> <li>&quot;pixels&quot; - either a reference to an array containing Imager::Color objects, an reference to an array containing Imager::Color::Float objects or a scalar containing packed color data. <p>If &quot;type&quot; is &quot;index&quot; then this can either be a reference to an array of palette color indexes or a scalar containing packed indexes.</p> <p>See &quot;Packed Color Data&quot; for information on the format of packed color data.</p> </li> <li>&quot;type&quot; - the type of pixel data supplied. If you supply an array reference then this is determined automatically. If you supply packed color data this defaults to '8bit', if your data is packed floating point color data then you need to set this to 'float'. <p>You can use &quot;float&quot; or &quot;8bit&quot; samples with any image.</p> <p>If this is &quot;index&quot; then &quot;pixels&quot; should be either an array of palette color indexes or a packed string of color indexes.</p> </li>
</ul> <p>Returns the number of pixels set.</p>
<p>Each of the following sets 5 pixels from (5, 10) through (9, 10) to blue, red, blue, red, blue:</p>

<pre>  my $red_color = Imager::Color-&gt;new(255, 0, 0);
  my $blue_color = Imager::Color-&gt;new(0, 0, 255);
  $image-&gt;setscanline(y=&gt;10, x=&gt;5, pixels=&gt;
                      [ ($blue_color, $red_color) x 2, $blue_color ]);
  # use floating point color instead, for 16-bit plus images
  my $red_colorf = Imager::Color::Float-&gt;new(1.0, 0, 0);
  my $blue_colorf = Imager::Color::Float-&gt;new(0, 0, 1.0);
  $image-&gt;setscanline(y=&gt;10, x=&gt;5, pixels=&gt;
                      [ ($blue_colorf, $red_colorf) x 2, $blue_colorf ]);
  # packed 8-bit data
  $image-&gt;setscanline(y=&gt;10, x=&gt;5, pixels=&gt;
                      pack(&quot;C*&quot;, ((0, 0, 255, 255), (255, 0, 0, 255)) x 2,
                            (0, 0, 255, 255)));
  # packed floating point samples
  $image-&gt;setscanline(y=&gt;10, x=&gt;5, type=&gt;'float', pixels=&gt;
                      pack(&quot;d*&quot;, ((0, 0, 1.0, 1.0), (1.0, 0, 0, 1.0)) x 2,
                            (0, 0, 1.0, 1.0)));
</pre>
<p>Copy even rows from one image to another:</p>

<pre>  for (my $y = 0; $y &lt; $im2-&gt;getheight; $y+=2) {
    $im1-&gt;setscanline(y=&gt;$y,
                      pixels=&gt;scalar($im2-&gt;getscanline(y=&gt;$y)));
  }
</pre>
<p>Set the blue channel to 0 for all pixels in an image. This could be done with convert too:</p>

<pre>  for my $y (0..$im-&gt;getheight-1) {
    my $row = $im-&gt;getscanline(y=&gt;$y);
    $row =~ s/(..).(.)/$1\0$2/gs;
    $im-&gt;setscanline(y=&gt;$y, pixels=&gt;$row);
  }
</pre> <dl> 
<dt><b>getscanline()</b></dt> 
<dd>Read all or part of a horizontal line of pixels from an image. This method is most useful in conjunction with &quot;<b>setscanline()</b>&quot;. <p>The parameters you can pass are:</p> </dd>
</dl> <ul> <li>&quot;y&quot; - vertical position of the scan line. This parameter is required.</li> <li>&quot;x&quot; - position to start on the scan line. Default: 0</li> <li>&quot;width&quot; - number of pixels to read. Default: $img-&gt;getwidth - x</li> <li>&quot;type&quot; - the type of pixel data to return. Default: &quot;8bit&quot;. <p>Permitted values are &quot;8bit&quot; and &quot;float&quot; and &quot;index&quot;.</p> </li>
</ul> <p>In list context this method will return a list of Imager::Color objects when <i>type</i> is &quot;8bit&quot;, or a list of Imager::Color::Float objects when <i>type</i> if &quot;float&quot;, or a list of integers when <i>type</i> is &quot;index&quot;.</p>
<p>In scalar context this returns a packed 8-bit pixels when <i>type</i> is &quot;8bit&quot;, or a list of packed floating point pixels when <i>type</i> is &quot;float&quot;, or packed palette color indexes when <i>type</i> is &quot;index&quot;.</p>
<p>The values of samples for which the image does not have channels is undefined. For example, for a single channel image the values of channels 1 through 3 are undefined.</p>
<p>Check image for a given color:</p>

<pre>  my $found;
  YLOOP: for my $y (0..$img-&gt;getheight-1) {
    my @colors = $img-&gt;getscanline(y=&gt;$y);
    for my $color (@colors) {
      my ($red, $green, $blue, $alpha) = $color-&gt;rgba;
      if ($red == $test_red &amp;&amp; $green == $test_green &amp;&amp; $blue == $test_blue
          &amp;&amp; $alpha == $test_alpha) {
        ++$found;
        last YLOOP;
      }
    }
  }
</pre>
<p>Or do it using packed data:</p>

<pre>  my $found;
  my $test_packed = pack(&quot;CCCC&quot;, $test_red, $test_green, $test_blue, 
                         $test_alpha);
  YLOOP: for my $y (0..$img-&gt;getheight-1) {
    my $colors = $img-&gt;getscanline(y=&gt;$y);
    while (length $colors) {
      if (substr($colors, 0, 4, '') eq $test_packed) {
        ++$found;
        last YLOOP;
      }
    }
  }
</pre>
<p>Some of the examples for &quot;<b>setscanline()</b>&quot; for more examples.</p> <dl> 
<dt><b>getsamples()</b></dt> 
<dd>Read specified channels from all or part of a horizontal line of pixels from an image. <p>The parameters you can pass are:</p> </dd>
</dl> <ul> <li>&quot;y&quot; - vertical position of the scan line. This parameter is required.</li> <li>&quot;x&quot; - position to start on the scan line. Default: 0</li> <li>&quot;width&quot; - number of pixels to read. Default: &quot;$img-&gt;getwidth - x&quot;</li> <li>&quot;type&quot; - the type of sample data to return. Default: &quot;8bit&quot;. <p>Permitted values are &quot;8bit&quot; and &quot;float&quot;.</p> <p>As of Imager 0.61 this can be &quot;16bit&quot; only for 16 bit images.</p> </li> <li>&quot;channels&quot; - a reference to an array of channels to return, where 0 is the first channel. Default: &quot;[ 0 .. $self-&gt;getchannels()-1 ]&quot;</li> <li>&quot;target&quot; - if an array reference is supplied in target then the samples will be stored here instead of being returned.</li> <li>&quot;offset&quot; - the offset within the array referenced by <i>target</i></li>
</ul> <p>In list context this will return a list of integers between 0 and 255 inclusive when <i>type</i> is &quot;8bit&quot;, or a list of floating point numbers between 0.0 and 1.0 inclusive when <i>type</i> is &quot;float&quot;.</p>
<p>In scalar context this will return a string of packed bytes, as with &quot; pack(&quot;C*&quot;, ...) &quot; when <i>type</i> is &quot;8bit&quot; or a string of packed doubles as with &quot; pack(&quot;d*&quot;, ...) &quot; when <i>type</i> is &quot;float&quot;.</p>
<p>If the <i>target</i> option is supplied then only a count of samples is returned.</p>
<p>Example: Check if any pixels in an image have a non-zero alpha channel:</p>

<pre>  my $has_coverage;
  for my $y (0 .. $img-&gt;getheight()-1) {
    my $alpha = $img-&gt;getsamples(y=&gt;$y, channels=&gt;[0]);
    if ($alpha =~ /[^\0]/) {
      ++$has_coverage;
      last;
    }
  }
</pre>
<p>Example: Convert a 2 channel gray image into a 4 channel RGBA image:</p>

<pre>  # this could be done with convert() instead
  my $out = Imager-&gt;new(xsize =&gt; $src-&gt;getwidth(), 
                        ysize =&gt; $src-&gt;getheight(),
                        channels =&gt; 4);
  for my $y ( 0 .. $src-&gt;getheight()-1 ) {
    my $data = $src-&gt;getsamples(y=&gt;$y, channels=&gt;[ 0, 0, 0, 1 ]);
    $out-&gt;setscanline(y=&gt;$y, pixels=&gt;$data);
  }
</pre>
<p>Retrieve 16-bit samples:</p>

<pre>  if ($img-&gt;bits == 16) {
    my @samples;
    $img-&gt;getsamples(x =&gt; 0, y =&gt; $y, target =&gt; \@samples, type =&gt; '16bit');
  }
</pre> <dl> 
<dt><b>setsamples()</b></dt> 
<dd>This allows writing of samples to an image. <p>Parameters:</p> </dd>
</dl> <ul> <li>&quot;y&quot; - vertical position of the scan line. This parameter is required.</li> <li>&quot;x&quot; - position to start on the scan line. Default: 0</li> <li>&quot;width&quot; - number of pixels to write. Default: &quot;$img-&gt;getwidth - x&quot;. The minimum of this and the number of pixels represented by the samples provided will be written.</li> <li>&quot;type&quot; - the type of sample data to write. This parameter is required. <p>This can be &quot;8bit&quot;, &quot;float&quot; or for 16-bit images only, &quot;16bit&quot;.</p> </li> <li>&quot;channels&quot; - a reference to an array of channels to return, where 0 is the first channel. Default: &quot;[ 0 .. $self-&gt;getchannels()-1 ]&quot;</li> <li>&quot;data&quot; - for a type of &quot;8bit&quot; or &quot;float&quot; this can be a reference to an array of samples or a scalar containing packed samples. If &quot;data&quot; is a scalar it may only contain characters from \x00 to \xFF. <p>For a type of &quot;16bit&quot; this can only be a reference to an array of samples to write.</p> <p>Required.</p> </li> <li>&quot;offset&quot; - the starting offset within the array referenced by <i>data</i>. If &quot;data&quot; is a scalar containing packed samples this offset is in samples.</li>
</ul> <p>Returns the number of samples written.</p>

<pre>  $targ-&gt;setsamples(y =&gt; $y, data =&gt; \@data);
  $targ-&gt;setsamples(y =&gt; $y, data =&gt; \@data, offset =&gt; $src-&gt;getchannels);
</pre>
<p>Copy from one image to another:</p>

<pre>  my $targ = Imager-&gt;new(xsize =&gt; $src-&gt;getwidth,
        ysize =&gt; $src-&gt;getheight, channels =&gt; $src-&gt;getchannels);
  for my $y (0 .. $targ-&gt;getheight()-1) {
    my $row = $src-&gt;getsamples(y =&gt; $y)
      or die $src-&gt;errstr;
    $targ-&gt;setsamples(y =&gt; $y, data =&gt; $row)
      or die $targ-&gt;errstr;;
  }
</pre>
<p>Compose an image from separate source channels:</p>

<pre>  my @src = ...; # images to work from, up to 4
  my $targ = Imager-&gt;new(xsize =&gt; $src[0]-&gt;getwidth,
     ysize =&gt; $src[0]-&gt;getheight, channels =&gt; scalar(@src));
  for my $y (0 .. $targ-&gt;getheight()-1) {
    for my $ch (0 .. $#src) {
      my $row = $src[$ch]-&gt;getsamples(y =&gt; $y, channels =&gt; [ 0 ]);
      $targ-&gt;setsamples(y =&gt; $y, data =&gt; $row, channels =&gt; [ $ch ] );
    }
  }
</pre> <h2>Packed Color Data</h2>
<p>The <b>getscanline()</b> and <b>setscanline()</b> methods can work with pixels packed into scalars. This is useful to remove the cost of creating color objects, but should only be used when performance is an issue.</p>
<p>The <b>getsamples()</b> and <b>setsamples()</b> methods can work with samples packed into scalars.</p>
<p>Packed data can either be 1 byte per sample or 1 double per sample.</p>
<p>Each pixel returned by <b>getscanline()</b> or supplied to <b>setscanline()</b> contains 4 samples, even if the image has fewer then 4 channels. The values of the extra samples as returned by <b>getscanline()</b> is not specified. The extra samples passed to <b>setscanline()</b> are ignored.</p>
<p>To produce packed 1 byte/sample pixels, use the pack &quot;C&quot; template:</p>

<pre>  my $packed_8bit_pixel = pack(&quot;CCCC&quot;, $red, $blue, $green, $alpha);
</pre>
<p>To produce packed double/sample pixels, use the pack &quot;d&quot; template:</p>

<pre>  my $packed_float_pixel = pack(&quot;dddd&quot;, $red, $blue, $green, $alpha);
</pre>
<p>Note that double/sample data is always stored using the C &quot;double&quot; type, never &quot;long double&quot;, even if &quot;perl&quot; is built with &quot;-Duselongdouble&quot;.</p>
<p>If you use a <i>type</i> parameter of &quot;index&quot; then the values are palette color indexes, not sample values:</p>

<pre>  my $im = Imager-&gt;new(xsize =&gt; 100, ysize =&gt; 100, type =&gt; 'paletted');
  my $black_index = $im-&gt;addcolors(colors =&gt; [ 'black' ]);
  my $red_index = $im-&gt;addcolors(colors =&gt; [ 'red' ]);
  # 2 pixels
  my $packed_index_data = pack(&quot;C*&quot;, $black_index, $red_index);
  $im-&gt;setscanline(y =&gt; $y, pixels =&gt; $packed_index_data, type =&gt; 'index');
</pre> <h2>Combine Types</h2>
<p>Some methods accept a &quot;combine&quot; parameter, this can be any of the following:</p>
<dl> 
<dt>&quot;none&quot;</dt> 
<dd>The fill pixel replaces the target pixel.</dd> 
<dt>&quot;normal&quot;</dt> 
<dd>The fill pixels alpha value is used to combine it with the target pixel.</dd> 
<dt>&quot;multiply&quot;</dt> 
 
<dt>&quot;mult&quot;</dt> 
<dd>Each channel of fill and target is multiplied, and the result is combined using the alpha channel of the fill pixel.</dd> 
<dt>&quot;dissolve&quot;</dt> 
<dd>If the alpha of the fill pixel is greater than a random number, the fill pixel is alpha combined with the target pixel.</dd> 
<dt>&quot;add&quot;</dt> 
<dd>The channels of the fill and target are added together, clamped to the range of the samples and alpha combined with the target.</dd> 
<dt>&quot;subtract&quot;</dt> 
<dd>The channels of the fill are subtracted from the target, clamped to be &gt;= 0, and alpha combined with the target.</dd> 
<dt>&quot;diff&quot;</dt> 
<dd>The channels of the fill are subtracted from the target and the absolute value taken this is alpha combined with the target.</dd> 
<dt>&quot;lighten&quot;</dt> 
<dd>The higher value is taken from each channel of the fill and target pixels, which is then alpha combined with the target.</dd> 
<dt>&quot;darken&quot;</dt> 
<dd>The higher value is taken from each channel of the fill and target pixels, which is then alpha combined with the target.</dd> 
<dt>&quot;hue&quot;</dt> 
<dd>The combination of the saturation and value of the target is combined with the hue of the fill pixel, and is then alpha combined with the target.</dd> 
<dt>&quot;sat&quot;</dt> 
<dd>The combination of the hue and value of the target is combined with the saturation of the fill pixel, and is then alpha combined with the target.</dd> 
<dt>&quot;value&quot;</dt> 
<dd>The combination of the hue and value of the target is combined with the value of the fill pixel, and is then alpha combined with the target.</dd> 
<dt>&quot;color&quot;</dt> 
<dd>The combination of the value of the target is combined with the hue and saturation of the fill pixel, and is then alpha combined with the target.</dd> 
<dt><b>combines()</b></dt> 
<dd>Returns a list of possible combine types.</dd>
</dl> <h2>BUGS</h2>
<p><b>box()</b> does not support anti-aliasing yet. Default color is not unified yet.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson.</p> <h2>SEE ALSO</h2>
<p>Imager(3), Imager::Cookbook(3)</p> <h2>REVISION</h2>
<p>$Revision$</p>
