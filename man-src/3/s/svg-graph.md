---
title: "SVG::Graph(3)"
name: "svg-graph"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-graph/"
description: "SVG::Graph – Visualize your data in Scalable Vector Graphics (SVG) format."
---

<p>SVG::Graph – Visualize your data in Scalable Vector Graphics (SVG) format.</p> <h2>SYNOPSIS</h2>
<pre><code>  use SVG::Graph;
  use SVG::Graph::Data;
  use SVG::Graph::Data::Datum;
  #create a new SVG document to plot in...
  my $graph = SVG::Graph-&gt;new(width=&gt;600,height=&gt;600,margin=&gt;30);
  #and create a frame to hold the data/glyphs
  my $frame = $graph-&gt;add_frame;
  #let's plot y = x^2
  my @data = map {SVG::Graph::Data::Datum-&gt;new(x=&gt;$_,y=&gt;$_^2)}
                 (1,2,3,4,5);
  my $data = SVG::Graph::Data-&gt;new(data =&gt; \@data);
  #put the xy data into the frame
  $frame-&gt;add_data($data);
  #add some glyphs to apply to the data in the frame
  $frame-&gt;add_glyph('axis',        #add an axis glyph
    'x_absolute_ticks' =&gt; 1,       #with ticks every one
                                   #unit on the x axis
    'y_absolute_ticks' =&gt; 1,       #and ticks every one
                                   #unit on the y axis
    'stroke'           =&gt; 'black', #draw the axis black
    'stroke-width'     =&gt; 2,       #and 2px thick
  );
  $frame-&gt;add_glyph('scatter',     #add a scatterplot glyph
    'stroke' =&gt; 'red',             #the dots will be outlined
                                   #in red,
    'fill'   =&gt; 'red',             #filled red,
    'fill-opacity' =&gt; 0.5,         #and 50% opaque
  );
  #print the graphic
  print $graph-&gt;draw;</code></pre><h2>DESCRIPTION</h2>
<p>SVG::Graph is a suite of perl modules for plotting data. SVG::Graph currently supports plots of one-, two- and three-dimensional data, as well as N-ary rooted trees. Data may be represented as:</p>

<pre> Glyph Name     Dimensionality supported
                1d      2d      3d      tree
 --------------------------------------------------------
 Axis                           x
 Bar Graph              x
 Bubble Plot                    x
 Heatmap Graph                  x
 Line Graph             x
 Pie Graph      x
 Scatter Plot           x
 Spline Graph           x
 Tree                                   x
</pre>
<p>SVG::Graph 0.02 is a pre-alpha release. Keep in mind that many of the glyphs are not very robust.</p> <h2>PLOTTING</h2>
<p>You need to create a SVG::Graph::Frame instance from the parent SVG::Graph instance for each set of data to be plotted. Datasets can be hierarchical, and to represent this, SVG::Graph::Frame instances can themselves contain subframes. SVG::Graph::Frame can contain:</p>

<pre> - multiple subframes as instances of SVG::Graph::Frame
 - a single SVG::Graph::Data instance
 - multiple SVG::Graph::Glyph instances with which to render
   the attached SVG::Graph::Data instance, and all SVG::Graph::Data
   instances attached to SVG::Graph::Frame subinstances
</pre>
<p>See SVG::Graph::Frame and SVG::Graph::Glyph for details.</p> <h3>ONE DATA SET</h3>
<pre> 1. create an SVG::Graph instance
 2. create an SVG::Graph::Frame instance by calling
    SVG::Graph::add_frame();
 3. create an SVG::Graph::Data instance, containing
    an SVG::Graph::Data::Datum instance for each data point.
 4. Attach the SVG::Graph::Data instance to your SVG::Graph::Frame
    using SVG::Graph::Frame::add_data();
 5. Attach glyphs to the SVG::Graph::Frame instance using
    SVG::Graph::Frame::add_glyph();
 6. Call SVG::Graph::draw();
</pre> <h3>MULTIPLE DATA SETS</h3>
<pre> 1. create an SVG::Graph instance
 2. create an SVG::Graph::Frame instance by calling
    SVG::Graph::add_frame();
 3. create an SVG::Graph::Data instance, containing
    an SVG::Graph::Data::Datum instance for each data point.
 4. Attach the SVG::Graph::Data instance to your SVG::Graph::Frame
    using SVG::Graph::Frame::add_data();
 5. Attach glyphs to the SVG::Graph::Frame instance using
    SVG::Graph::Frame::add_glyph();
 6. repeat [2-5] for each additional data set to be added.
    add_frame() can be called on SVG::Graph to add top-level data
    sets, or SVG::Graph::Frame to add hierarchical data sets.
 7. Call SVG::Graph::draw();
</pre> <h2>FEEDBACK</h2>
<p>Send an email to the svg-graph-developers list. For more info, visit the project page at http://www.sf.net/projects/svg-graph</p> <h2>AUTHORS</h2>
<pre> Allen Day,      &lt;allenday@ucla.edu&gt;
 Chris To,       &lt;crsto@ucla.edu&gt;
</pre> <h2>CONTRIBUTORS</h2>
<pre> James Chen,     &lt;chenj@seas.ucla.edu&gt;
 Brian O'Connor, &lt;boconnor@ucla.edu&gt;
</pre> <h2>SEE ALSO</h2>
<p>SVG</p> <h2>METHODS</h2> <h3>new</h3>
<pre> Title   : new
 Usage   : my $graph = SVG::Graph-&gt;new(width=&gt;600,
                                       height=&gt;600,
                                       margin=&gt;20);
 Function: creates a new SVG::Graph object
 Returns : a SVG::Graph object
 Args    : width =&gt; the width of the SVG 
           height =&gt; the height of the SVG
           margin =&gt; margin for the root frame
</pre> <h3>init</h3>
<pre> Title   : init
 Usage   :
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>width</h3>
<pre> Title   : width
 Usage   : $obj-&gt;width($newval)
 Function: 
 Example : 
 Returns : value of width (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>height</h3>
<pre> Title   : height
 Usage   : $obj-&gt;height($newval)
 Function: 
 Example : 
 Returns : value of height (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>margin</h3>
<pre> Title   : margin
 Usage   : $obj-&gt;margin($newval)
 Function: 
 Example : 
 Returns : value of margin (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>svg</h3>
<pre> Title   : svg
 Usage   : $obj-&gt;svg($newval)
 Function: 
 Example : 
 Returns : value of svg (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>add_frame</h3>
<pre> Title   : add_frame
 Usage   : my $frame = $graph-&gt;add_frame
 Function: adds a Frame to the current Graph
 Returns : a SVG::Graph::Frame object
 Args    : a hash.  usable keys:
             frame_transform (optional)
               'top' default orientation
               'bottom' rotates graph 180 deg (about the center)
               'right' points top position towards right
               'left' points top position towards left
</pre> <h3>frames</h3>
<pre> Title   : frames
 Usage   : get/set
 Function:
 Example :
 Returns : 
 Args    :
</pre> <h3>xoffset</h3>
<pre> Title   : xoffset
 Usage   : $obj-&gt;xoffset($newval)
 Function: 
 Example : 
 Returns : value of xoffset (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>yoffset</h3>
<pre> Title   : yoffset
 Usage   : $obj-&gt;yoffset($newval)
 Function: 
 Example : 
 Returns : value of yoffset (a scalar)
 Args    : on set, new value (a scalar or undef, optional)
</pre> <h3>draw</h3>
<pre> Title   : draw
 Usage   : $graph=&gt;draw
 Function: depends on child glyph implementations 
 Returns : xmlifyied SVG object
 Args    : none
</pre>
