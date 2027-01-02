---
title: "SVG::TT::Graph::HeatMap(3)"
name: "svg-tt-graph-heatmap"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-tt-graph-heatmap/"
description: "SVG::TT::Graph::HeatMap – Create presentation quality SVG HeatMap graph of XYZ data points easily"
---

<p>SVG::TT::Graph::HeatMap – Create presentation quality SVG HeatMap graph of XYZ data points easily</p> <h2>SYNOPSIS</h2>
<pre><code>  use SVG::TT::Graph::HeatMap;
  my @data_cpu = (
                   {  x        =&gt; x_point1,
                      y_point1 =&gt; 10,
                      y_point2 =&gt; 200,
                      y_point3 =&gt; 1000,
                   },
                   {  x        =&gt; x_point2,
                      y_point1 =&gt; 100,
                      y_point2 =&gt; 400,
                      y_point3 =&gt; 500,
                   },
                   {  x        =&gt; x_point3,
                      y_point1 =&gt; 1000,
                      y_point2 =&gt; 600,
                      y_point3 =&gt; 0,
                   },
                 );
  my $graph = SVG::TT::Graph::HeatMap-&gt;new(
                                            { block_height =&gt; 24,
                                              block_width  =&gt; 24,
                                              gutter_width =&gt; 1,
                                            } );
  $graph-&gt;add_data(
                    { 'data'  =&gt; \@data_cpu,
                      'title' =&gt; 'CPU',
                    } );
  print "Content-type: image/svg+xml\n\n";
  print $graph-&gt;burn();</code></pre><h2>DESCRIPTION</h2>
<p>This object aims to allow you to easily create high quality SVG HeatMap graphs of XYZ data. You can either use the default style sheet or supply your own.</p>
<p>Please note, the height and width of the final image is computed from the size of the labels, block_height/block_with and gutter_size.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  use SVG::TT::Graph::HeatMap;
  my $graph = SVG::TT::Graph::HeatMap-&gt;new({
    # Optional - defaults shown
    block_height =&gt; 24,
    block_width  =&gt; 24,
    gutter_width =&gt; 1,
    'y_axis_order' =&gt; [],
  });
</pre>
<p>The constructor takes a hash reference with values defaulted to those shown above - with the exception of style_sheet which defaults to using the internal style sheet.</p> <h3><b>add_data()</b></h3>
<pre>  my @data_cpu = (
                   {  x        =&gt; x_point1,
                      y_point1 =&gt; 10,
                      y_point2 =&gt; 200,
                      y_point3 =&gt; 1000,
                   },
                   {  x        =&gt; x_point2,
                      y_point1 =&gt; 100,
                      y_point2 =&gt; 400,
                      y_point3 =&gt; 500,
                   },
                   {  x        =&gt; x_point3,
                      y_point1 =&gt; 1000,
                      y_point2 =&gt; 600,
                      y_point3 =&gt; 0,
                   },
                 );
  or
   my @data_cpu = ( ['x',        'y_point1', 'y_point2', 'y_point3'],
                 ['x_point1', 10,         200,        5],
                 ['x_point2', 100,        400,        1000],
                 ['x_point3', 1000,       600,        0],
               );
  $graph-&gt;add_data({
    'data' =&gt; \@data_cpu,
    'title' =&gt; 'CPU',
  });
</pre>
<p>This method allows you to add data to the graph object. The data are expected to be either a array of hashes or as a 2D matrix (array of arrays), with the Y-axis as the first arrayref, and the X-axis values in the first element of subsequent arrayrefs.</p> <h3><b>clear_data()</b></h3>
<pre>  my $graph-&gt;clear_data();
</pre>
<p>This method removes all data from the object so that you can reuse it to create a new graph but with the same config options.</p> <h3><b>burn()</b></h3>
<pre>  print $graph-&gt;burn();
</pre>
<p>This method processes the template with the data and config which has been set and returns the resulting SVG.</p>
<p>This method will croak unless at least one data set has been added to the graph object.</p> <h3>config methods</h3>
<pre>  my $value = $graph-&gt;method();
  my $confirmed_new_value = $graph-&gt;method($value);
</pre>
<p>The following is a list of the methods which are available to change the config of the graph object after it has been created.</p>
<dl> 
<dt><b>compress()</b></dt> 
<dd>Whether or not to compress the content of the SVG file (Compress::Zlib required).</dd> 
<dt><b>tidy()</b></dt> 
<dd>Whether or not to tidy the content of the SVG file (XML::Tidy required).</dd> 
<dt><b>block_width()</b></dt> 
<dd>The width of the blocks in px.</dd> 
<dt><b>block_height()</b></dt> 
<dd>The height of the blocks in px.</dd> 
<dt><b>gutter()</b></dt> 
<dd>The space between the blocks in px.</dd> 
<dt><b>y_axis_order()</b></dt> 
<dd> <pre> This is order the columns are presented on the y-axis, if the data is in a Array of hashes,
 this has to be set, however is the data is in an 2D matrix (array of arrays), it will use
 the order presented in the header array. 
 If the data is given in a 2D matrix, and the y_axis_order is set, the y_axis_order will take 
 prescience.
    </pre> </dd>
</dl> <h2>EXAMPLES</h2>
<p>For examples look at the project home page http://leo.cuckoo.org/projects/SVG-TT-Graph/</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>SVG::TT::Graph, SVG::TT::Graph::Line, SVG::TT::Graph::Bar, SVG::TT::Graph::BarHorizontal, SVG::TT::Graph::BarLine, SVG::TT::Graph::Pie, SVG::TT::Graph::Bubble, Compress::Zlib, XML::Tidy</p>
