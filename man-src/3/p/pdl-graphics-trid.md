---
title: "PDL::Graphics::TriD(3)"
name: "pdl-graphics-trid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-graphics-trid/"
description: "PDL::Graphics::TriD – PDL 3D interface"
---

<p>PDL::Graphics::TriD – PDL 3D interface</p> <h2>SYNOPSIS</h2>
<pre><code> use PDL::Graphics::TriD;
 # Generate a somewhat interesting sequence of points:
 $t = sequence(100)/10;
 $x = sin($t); $y = cos($t), $z = $t;
 $coords = cat($x, $y, $z)-&gt;transpose;
 my $red = cos(2*$t); my $green = sin($t); my $blue = $t;
 $colors = cat($red, $green, $blue)-&gt;transpose;
 # After each graph, let the user rotate and
 # wait for them to press 'q', then make new graph
 line3d($coords);       # $coords = (3,n,...)
 line3d($coords,$colors);  # $colors = (3,n,...)
 line3d([$x,$y,$z]);
 # Generate a somewhat interesting sequence of surfaces
 $surf1 = (rvals(100, 100) / 50)**2 + sin(xvals(100, 100) / 10);
 $surf2 = sqrt(rvals(zeroes(50,50))/2);
 $x = sin($surface); $y = cos($surface), $z = $surface;
 $coords = cat($x, $y, $z)-&gt;transpose;
 $red = cos(2*$surface); $green = sin($surface); $blue = $surface;
 $colors = cat($red, $green, $blue)-&gt;transpose;
 imagrgb([$red,$green,$blue]);     # 2-d ndarrays
 lattice3d([$surf1]);
 points3d([$x,$y,$z]);
 spheres3d([$x,$y,$z]);  # preliminary implementation
 hold3d(); # the following graphs are on top of each other and the previous
 line3d([$x,$y,$z]);
 line3d([$x,$y,$z+1]);
 $pic = grabpic3d(); # Returns the picture in a (3,$x,$y) float ndarray (0..1).
 release3d(); # the next graph will again wipe out things.</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a generic 3D plotting interface for PDL. Points, lines and surfaces (among other objects) are supported.</p>
<p>With OpenGL, it is easy to manipulate the resulting 3D objects with the mouse in real time - this helps data visualization a lot.</p> <h2>SELECTING A DEVICE</h2>
<p>The default device for TriD is currently OpenGL. You can specify a different device either in your program or in the environment variable &quot;PDL_3D_DEVICE&quot;. The one specified in the program takes priority.</p>
<p>The currently available devices are</p>
<dl> 
<dt>GL</dt> 
<dd>OpenGL</dd> 
<dt>GLpic</dt> 
<dd>OpenGL but off-line (pixmap) rendering and writing to a graphics file.</dd> 
<dt>VRML (<i> Not available this release </i>)</dt> 
<dd>VRML objects rendering. This writes a VRML file describing the scene. This VRML file can then be read with a browser.</dd>
</dl> <h2>ONLINE AND OFFLINE VISUALIZATION</h2>
<p>TriD offers both on- and off-line visualization. Currently the interface w.r.t. this division is still much in motion.</p>
<p>For OpenGL you can select either on- or off-line rendering. VRML is currently always offline (this may change later, if someone bothers to write the java(script) code to contact PDL and wait for the next PDL image over the network.</p> <h2>COORDINATE SPECIFICATIONS</h2>
<p>Specifying a set of coordinates is generally a context-dependent operation. For a traditional 3D surface plot, you'll want two of the coordinates to have just the xvals and yvals of the ndarray, respectively. For a line, you would generally want to have one coordinate held at zero and the other advancing.</p>
<p>This module tries to make a reasonable way of specifying the context while letting you do whatever you want by overriding the default interpretation.</p>
<p>The alternative syntaxes for specifying a set of coordinates (or colors) are</p>

<pre>   $ndarray                             # MUST have 3 as first dim.
  [$ndarray]
  [$ndarray1,$ndarray2]
  [$ndarray1,$ndarray2,$ndarray3]
  [CONTEXT,$ndarray]
  [CONTEXT,$ndarray1,$ndarray2]
  [CONTEXT,$ndarray1,$ndarray2,$ndarray3]
</pre>
<p>where &quot;CONTEXT&quot; is a string describing in which context you wish these ndarrays to be interpreted. Each routine specifies a default context which is explained in the routines documentation. Context is usually used only to understand what the user wants when they specify less than 3 ndarrays.</p>
<p>The following contexts are currently supported:</p>
<dl> 
<dt>SURF2D</dt> 
<dd>A 2-D lattice. &quot; [$ndarray] &quot; is interpreted as the Z coordinate over a lattice over the first dimension. Equivalent to &quot;[$ndarray-&gt;xvals, $ndarray-&gt;yvals, $ndarray]&quot;.</dd> 
<dt>POLAR2D</dt> 
<dd>A 2-D polar coordinate system. &quot; [$ndarray] &quot; is interpreted as the z coordinate over theta and r (theta = the first dimension of the ndarray).</dd> 
<dt>COLOR</dt> 
<dd>A set of colors. &quot; [$ndarray] &quot; is interpreted as grayscale color (equivalent to &quot; [$ndarray,$ndarray,$ndarray] &quot;).</dd> 
<dt>LINE</dt> 
<dd>A line made of 1 or 2 coordinates. &quot; [$ndarray] &quot; is interpreted as &quot;[$ndarray-&gt;xvals,$ndarray,0]&quot;. &quot; [$ndarray1,$ndarray2] &quot; is interpreted as &quot;[$ndarray1,$ndarray2,$ndarray1-&gt;xvals]&quot;.</dd>
</dl>
<p>What makes contexts useful is that if you want to plot points instead of the full surface you plotted with</p>

<pre>  imag3d([$zcoords]);
</pre>
<p>you don't need to start thinking about where to plot the points:</p>

<pre>  points3d([SURF2D,$zcoords]);
</pre>
<p>will do exactly the same.</p> <h3>Wrapping your head around 3d surface specifications</h3>
<p>Let's begin by thinking about how you might make a 2d data plot. If you sampled your data at regular intervals, you would have a time series y(t) = (y0, y1, y2, ...). You could plot y vs t by computing t0 = 0, t1 = dt, t2 = 2 * dt, and then plotting (t0, y0), (t1, y1), etc.</p>
<p>Next suppose that you measured x(t) and y(t). You can still plot y vs t, but you can also plot y vs x by plotting (x0, y0), (x1, y1), etc. The x-values don't have to increase monotonically: they could back-track on each other, for example, like the latitude and longitude of a boat on a lake. If you use plplot, you would plot this data using &quot;$pl-&gt;xyplot($x, $y, PLOTTYPE =&gt; 'POINTS')&quot;.</p>
<p>Good. Now let's add a third coordinate, z(t). If you actually sampled x and y at regular intervals, so that x and y lie on a grid, then you can construct a grid for z(x, y), and you would get a surface. This is the situation in which you would use mesh3d([$surface]).</p>
<p>Of course, your data is not required to be regularly gridded. You could, for example, be measuring the flight path of a bat flying after mosquitos, which could be wheeling and arching all over the space. This is what you might plot using &quot;line3d([$x, $y, $z])&quot;. You could plot the trajectories of multiple bats, in which case $x, $y, and $z would have multiple columns, but in general you wouldn't expect them to be coordinated.</p>
<p>More generally, each coordinate is expected to be arranged in a 3D fashion, similar to &quot;3,x,y&quot;. The &quot;3&quot; is the actual 3D coordinates of each point. The &quot;x,y&quot; help with gridding, because each point at &quot;x,y&quot; is expected to have as geographical neighbours &quot;x+1,y&quot;, &quot;x-1,y&quot;, &quot;x,y+1&quot;, &quot;x,y-1&quot;, and the grid polygon-building relies on that. This is how, and why, the 3D earth in &quot;demo 3d&quot; arranges its data.</p>

<pre> use PDL;
 use PDL::Graphics::TriD;
 # Draw out a trajectory in three-space
 $t = sequence(100)/10;
 $x = sin($t); $y = cos($t); $z = $t;
 # Plot the trajectory as (x(t), y(t), z(t))
 print &quot;using line3d to plot a trajectory (press q when you're done twiddling)\n&quot;;
 line3d [$x,$y,$z];
 # If you give it a single ndarray, it expects
 # the data to look like
 # ((x1, y1, z1), (x2, y2, z2), ...)
 # which is why we have to do the exchange:
 $coords = cat($x, $y, $z)-&gt;transpose;
 print &quot;again, with a different coordinate syntax (press q when you're done twiddling)\n&quot;;
 line3d $coords;
 # Draw a regularly-gridded surface:
 $surface = sqrt(rvals(zeroes(50,50))/2);
 print &quot;draw a mesh of a regularly-gridded surface using mesh3d\n&quot;;
 mesh3d [$surface];
 print &quot;draw a regularly-gridded surface using imag3d\n&quot;;
 imag3d [$surface], {Lines=&gt;0};
 # Draw a mobius strip:
 $two_pi = 8 * atan2(1,1);
 $t = sequence(51) / 50 * $two_pi;
 # We want three paths:
 $mobius1_x = cos($t) + 0.5 * sin($t/2);
 $mobius2_x = cos($t);
 $mobius3_x = cos($t) - 0.5 * sin($t/2);
 $mobius1_y = sin($t) + 0.5 * sin($t/2);
 $mobius2_y = sin($t);
 $mobius3_y = sin($t) - 0.5 * sin($t/2);
 $mobius1_z = $t - $two_pi/2;
 $mobius2_z = zeroes($t);
 $mobius3_z = $two_pi/2 - $t;
 $mobius_x = cat($mobius1_x, $mobius2_x, $mobius3_x);
 $mobius_y = cat($mobius1_y, $mobius2_y, $mobius3_y);
 $mobius_z = cat($mobius1_z, $mobius2_z, $mobius3_z);
 $mobius_surface = cat($mobius_x, $mobius_y, $mobius_z)-&gt;mv(2,0);
 print &quot;A mobius strip using line3d one way\n&quot;;
 line3d $mobius_surface;
 print &quot;A mobius strip using line3d the other way\n&quot;;
 line3d $mobius_surface-&gt;xchg(1,2);
 print &quot;A mobius strip using mesh3d\n&quot;;
 mesh3d $mobius_surface;
 print &quot;The same mobius strip using imag3d\n&quot;;
 imag3d $mobius_surface, {Lines =&gt; 0};
</pre> <h2>SIMPLE ROUTINES</h2>
<p>Because using the whole object-oriented interface for doing all your work might be cumbersome, the following shortcut routines are supported:</p> <h2>FUNCTIONS</h2> <h3>line3d</h3>
<p>3D line plot, defined by a variety of contexts.</p>
<p>Implemented by PDL::Graphics::TriD::LineStrip.</p>

<pre> line3d ndarray(3,x), {OPTIONS}
 line3d [CONTEXT], {OPTIONS}
</pre>
<p>Example:</p>

<pre> pdl&gt; line3d [sqrt(rvals(zeroes(50,50))/2)]
 - Lines on surface
 pdl&gt; line3d [$x,$y,$z]
 - Lines over X, Y, Z
 pdl&gt; line3d $coords
 - Lines over the 3D coordinates in $coords.
</pre>
<p>Note: line plots differ from mesh plots in that lines only go in one direction. If this is unclear try both!</p>
<p>See module documentation for more information on contexts and options</p> <h3>line3d_segs</h3>
<p>3D line plot of non-continuous segments, defined by a variety of contexts.</p>
<p>Implemented by PDL::Graphics::TriD::Lines. Handles pairs of vertices as produced by &quot;contour_segments&quot; in PDL::ImageND.</p>

<pre> line3d_segs ndarray(3,x), {OPTIONS}
 line3d_segs [CONTEXT], {OPTIONS}
</pre>

<pre>  use PDL::ImageND
  $size = 5;
  $x = xvals($size+1,$size+1) / $size;
  $y = yvals($size+1,$size+1) / $size;
  $z = 0.5 + 0.5 * (sin($x*6.3) * sin($y*6.3)) ** 3;
  $points = cat($x,$y,$z)-&gt;mv(-1,0)
  ($segs, $cnt) = contour_segments(pdl(0.203,0.276), $z, $points)
  $segs = $segs-&gt;slice(',0:'.$cnt-&gt;max)
  line3d_segs $segs
</pre> <h3>imag3d</h3>
<p>3D rendered image plot, defined by a variety of contexts</p>
<p>Implemented by PDL::Graphics::TriD::SLattice_S.</p>
<p>The variant, &quot;imag3d_ns&quot;, is implemented by PDL::Graphics::TriD::SLattice.</p>

<pre> imag3d ndarray(3,x,y), {OPTIONS}
 imag3d [ndarray,...], {OPTIONS}
</pre>
<p>Example:</p>

<pre> pdl&gt; imag3d [sqrt(rvals(zeroes(50,50))/2)], {Lines=&gt;0};
 - Rendered image of surface
</pre>
<p>See module documentation for more information on contexts and options</p> <h3>mesh3d</h3>
<p>3D mesh plot, defined by a variety of contexts</p>
<p>Implemented by PDL::Graphics::TriD::Lattice.</p>

<pre> mesh3d ndarray(3,x,y), {OPTIONS}
 mesh3d [ndarray,...], {OPTIONS}
</pre>
<p>Example:</p>

<pre> pdl&gt; mesh3d [sqrt(rvals(zeroes(50,50))/2)]
 - mesh of surface
</pre>
<p>Note: a mesh is defined by two sets of lines at right-angles (i.e. this is how is differs from line3d).</p>
<p>See module documentation for more information on contexts and options</p> <h3>lattice3d</h3>
<p>alias for mesh3d</p> <h3>trigrid3d</h3>
<p>Show a triangular mesh, giving $vertices and $faceidx which is a series of triplets of indices into the vertices, each describing one triangle. The order of points matters for the shading - the normal vector points towards the clockface if the points go clockwise.</p>
<p>Options: &quot;Smooth&quot; (on by default), &quot;Lines&quot; (off by default), &quot;ShowNormals&quot; (off by default, useful for debugging).</p>
<p>Implemented by PDL::Graphics::TriD::STrigrid_S.</p> <h3>trigrid3d_ns</h3>
<p>Like &quot;trigrid3d&quot;, but without shading or normals.</p>
<p>Implemented by PDL::Graphics::TriD::STrigrid.</p> <h3>points3d</h3>
<p>3D points plot, defined by a variety of contexts</p>
<p>Implemented by PDL::Graphics::TriD::Points.</p>

<pre> points3d ndarray(3), {OPTIONS}
 points3d [ndarray,...], {OPTIONS}
</pre>
<p>Example:</p>

<pre> pdl&gt; points3d [sqrt(rvals(zeroes(50,50))/2)];
 - points on surface
</pre>
<p>See module documentation for more information on contexts and options</p> <h3>spheres3d</h3>
<p>3D spheres plot (preliminary implementation)</p>
<p>This is a preliminary implementation as a proof of concept. It has fixed radii for the spheres being drawn and no control of color or transparency.</p>
<p>Implemented by PDL::Graphics::TriD::Spheres.</p>

<pre> spheres3d ndarray(3), {OPTIONS}
 spheres3d [ndarray,...], {OPTIONS}
</pre>
<p>Example:</p>

<pre> pdl&gt; spheres3d ndcoords(10,10,10)-&gt;clump(1,2,3)
 - lattice of spheres at coordinates on 10x10x10 grid
</pre> <h3>imagrgb</h3>
<p>2D RGB image plot (see also imag2d)</p>
<p>Implemented by PDL::Graphics::TriD::Image.</p>

<pre> imagrgb ndarray(3,x,y), {OPTIONS}
 imagrgb [ndarray,...], {OPTIONS}
</pre>
<p>This would be used to plot an image, specifying red, green and blue values at each point. Note: contexts are very useful here as there are many ways one might want to do this.</p>
<p>e.g.</p>

<pre> pdl&gt; $x=sqrt(rvals(zeroes(50,50))/2)
 pdl&gt; imagrgb [0.5*sin(8*$x)+0.5,0.5*cos(8*$x)+0.5,0.5*cos(4*$x)+0.5]
</pre> <h3>imagrgb3d</h3>
<p>2D RGB image plot as an object inside a 3D space</p>
<p>Implemented by PDL::Graphics::TriD::Image.</p>

<pre> imagrgb3d ndarray(3,x,y), {OPTIONS}
 imagrgb3d [ndarray,...], {OPTIONS}
</pre>
<p>The ndarray gives the colors. The option allowed is Points, which should give 4 3D coordinates for the corners of the polygon, either as an ndarray or as array ref. The default is [[0,0,0],[1,0,0],[1,1,0],[0,1,0]].</p>
<p>e.g.</p>

<pre> pdl&gt; imagrgb3d $colors, {Points =&gt; [[0,0,0],[1,0,0],[1,0,1],[0,0,1]]};
 - plot on XZ plane instead of XY.
</pre> <h3>grabpic3d</h3>
<p>Grab a 3D image from the screen.</p>

<pre> $pic = grabpic3d();
</pre>
<p>The returned ndarray has dimensions (3,$x,$y) and is of type float (currently). XXX This should be altered later.</p> <h3>contour3d</h3>
<pre> contour3d $d,[$x,$y,$z],[$r,$g,$b], {OPTIONS}
</pre>
<p>where $d is a 2D pdl of data to be contoured. &quot;[$x,$y,$z]&quot; define a 3D map of $d into the visualization space. &quot;[$r,$g,$b]&quot; is an optional &quot;[3,1]&quot; ndarray specifying the contour color and $options is a hash reference to a list of options documented below. Contours can also be coloured by value using the set_color_table function.</p>
<p>Implemented by PDL::Graphics::TriD::Contours.</p> <h3>hold3d, release3d</h3>
<p>Keep / don't keep the previous objects when plotting new 3D objects</p>

<pre> hold3d();
 release3d();
</pre>
<p>or</p>

<pre> hold3d(1);
 hold3d(0);
</pre> <h3>keeptwiddling3d, nokeeptwiddling3d</h3>
<p>Wait / don't wait for 'q' after displaying a 3D image.</p>
<p>Usually, when showing 3D images, the user is given a chance to rotate it and then press 'q' for the next image. However, sometimes (for e.g. animation) this is undesirable and it is more desirable to just run one step of the event loop at a time.</p>

<pre> keeptwiddling3d();
 nokeeptwiddling3d();
</pre>
<p>or</p>

<pre> keeptwiddling3d(1);
 keeptwiddling3d(0);
</pre>
<p>When an image is added to the screen, keep twiddling it until user explicitly presses 'q'.</p>

<pre> keeptwiddling3d();
 imag3d(..);
 nokeeptwiddling3d();
 $o = imag3d($c);
 do {
        $c .= nextfunc($c);
        $o-&gt;data_changed;
 } while(!twiddle3d()); # animate one step, then iterate
 keeptwiddling3d();
 twiddle3d(); # wait one last time
</pre> <h3>twiddle3d</h3>
<p>Wait for the user to rotate the image in 3D space.</p>
<p>Let the user rotate the image in 3D space, either for one step or until they press 'q', depending on the 'keeptwiddling3d' setting. If 'keeptwiddling3d' is not set the routine returns immediately and indicates that a 'q' event was received by returning 1. If the only events received were mouse events, returns 0.</p> <h3>close3d</h3>
<p>Close the currently-open 3D window.</p> <h2>CONCEPTS</h2>
<p>The key concepts (object types) of TriD are explained in the following:</p> <h3>Object</h3>
<p>In this 3D abstraction, everything that you can &quot;draw&quot; without using indices is an Object. That is, if you have a surface, each vertex is not an object and neither is each segment of a long curve. The whole curve (or a set of curves) is the lowest level Object.</p>
<p>Transformations and groups of Objects are also Objects.</p>
<p>A Window is simply an Object that has subobjects.</p> <h3>Twiddling</h3>
<p>Because there is no eventloop in Perl yet and because it would be hassleful to do otherwise, it is currently not possible to e.g. rotate objects with your mouse when the console is expecting input or the program is doing other things. Therefore, you need to explicitly say &quot;$window-&gt;<b>twiddle()</b>&quot; in order to display anything.</p> <h2>OBJECTS</h2>
<p>The following types of objects are currently supported. Those that do not have a calling sequence described here should have their own manual pages.</p>
<p>There are objects that are not mentioned here; they are either internal to PDL3D or in rapidly changing states. If you use them, you do so at your own risk.</p>
<p>The syntax &quot;PDL::Graphics::TriD::Scale(x,y,z)&quot; here means that you create an object like</p>

<pre>        $c = PDL::Graphics::TriD::Scale-&gt;new($x,$y,$z);
</pre> <h3>PDL::Graphics::TriD::LineStrip</h3>
<p>This is just a line or a set of lines. The arguments are 3 1-or-more-D ndarrays which describe the vertices of a continuous line and an optional color ndarray (which is 1-D also and simply defines the color between red and blue. This will probably change).</p> <h3>PDL::Graphics::TriD::Lines</h3>
<p>This is just a line or a set of lines. The arguments are 3 1-or-more-D ndarrays where each contiguous pair of vertices describe a line segment and an optional color ndarray (which is 1-D also and simply defines the color between red and blue. This will probably change).</p> <h3>PDL::Graphics::TriD::Image</h3>
<p>This is a 2-dimensional RGB image consisting of colored rectangles. With OpenGL, this is implemented by texturing so this should be relatively memory and execution-time-friendly.</p> <h3>PDL::Graphics::TriD::Lattice</h3>
<p>This is a 2-D set of points connected by lines in 3-space. The constructor takes as arguments 3 2-dimensional ndarrays.</p> <h3>PDL::Graphics::TriD::Points</h3>
<p>This is simply a set of points in 3-space. Takes as arguments the x, y and z coordinates of the points as ndarrays.</p> <h3>PDL::Graphics::TriD::Scale(x,y,z)</h3>
<p>Self-explanatory</p> <h3>PDL::Graphics::TriD::Translation(x,y,z)</h3>
<p>Ditto</p> <h3>PDL::Graphics::TriD::Quaternion(c,x,y,z)</h3>
<p>One way of representing rotations is with quaternions. See the appropriate man page.</p> <h3>PDL::Graphics::TriD::ViewPort</h3>
<p>This is a special class: in order to obtain a new viewport, you need to have an earlier viewport on hand. The usage is:</p>

<pre>  $new_vp = $old_vp-&gt;new_viewport($x0,$y0,$x1,$y1);
</pre>
<p>where $x0 etc are the coordinates of the upper left and lower right corners of the new viewport inside the previous (relative to the previous viewport in the (0,1) range.</p>
<p>Every implementation-level window object should implement the new_viewport method.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 1997 Tuomas J. Lukka (lukka@husc.harvard.edu). Documentation contributions from Karl Glazebrook (kgb@aaoepp.aao.gov.au). All rights reserved. There is no warranty. You are allowed to redistribute this software / documentation under certain conditions. For details, see the file COPYING in the PDL distribution. If this file is separated from the PDL distribution, the copyright notice should be included in the file.</p>
