---
title: "SVG::TT::Graph::Bubble(3)"
name: "svg-tt-graph-bubble"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-tt-graph-bubble/"
description: "SVG::TT::Graph::Bubble – Create presentation quality SVG Bubble plot"
---

<p>SVG::TT::Graph::Bubble – Create presentation quality SVG Bubble plot</p> <h2>SYNOPSIS</h2>
<pre><code>use SVG::TT::Graph::Bubble;
my @data = ( 2, 15, 18.10, 6, 19, 0.10, 12, 17, 12.92, 17, 10, 17.97 );
my $graph = SVG::TT::Graph::Bubble-&gt;new( { 'height' =&gt; '500',
'width' =&gt; '300',
} );
$graph-&gt;add_data( { 'data' =&gt; \@data_cpu,
'title' =&gt; 'CPU',
} );
print "Content-type: image/svg+xml\n\n"; print $graph-&gt;burn();</code></pre><h2>DESCRIPTION</h2>
<p>This object aims to allow you to easily create high quality SVG Bubble plot graphs using xyz data. You can either use the default style sheet or supply your own. Either way there are many options which can be configured to give you control over how the graph is generated - with or without a key, data elements at each point, title, subtitle etc.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  use SVG::TT::Graph::Bubble;
  my $graph = SVG::TT::Graph::Bubble-&gt;new({
    # Optional - defaults shown
    'height'              =&gt; 500,
    'width'               =&gt; 300,
    'show_y_labels'       =&gt; 1,
    'yscale_divisions'    =&gt; '',
    'min_yscale_value'    =&gt; 0,
    'max_yscale_value'    =&gt; '',
    'show_x_labels'       =&gt; 1,
    'xscale_divisions'    =&gt; '',
    'min_xscale_value'    =&gt; '',
    'max_xscale_value'    =&gt; '',
    'stagger_x_labels'    =&gt; 0,
    'rotate_x_labels'     =&gt; 0,
    'y_label_formatter'   =&gt; sub { return @_ },
    'x_label_formatter'   =&gt; sub { return @_ },
    'show_data_values'    =&gt; 1,
    'rollover_values'     =&gt; 0,
    'area_fill'           =&gt; 0,
    'show_x_title'        =&gt; 0,
    'x_title'             =&gt; 'X Field names',
    'show_y_title'        =&gt; 0,
    'y_title'             =&gt; 'Y Scale',
    'show_graph_title'    =&gt; 0,
    'graph_title'         =&gt; 'Graph Title',
    'show_graph_subtitle' =&gt; 0,
    'graph_subtitle'      =&gt; 'Graph Sub Title',
    'key'                 =&gt; 0,
    'key_position'        =&gt; 'right',
    # Stylesheet defaults
    'style_sheet'         =&gt; '/includes/graph.css', # internal stylesheet
    'random_colors'       =&gt; 0,
    'bubble_fill'   =&gt; 0.4,
    'bubble_border_stroke'   =&gt; 0,
  });
</pre>
<p>The constructor takes a hash reference with values defaulted to those shown above - with the exception of style_sheet which defaults to using the internal style sheet.</p> <h3><b>add_data()</b></h3>
<pre>  my @data = ( 2,  15, 18.10, 
               6,  19, 0.10, 
               12, 17, 12.92, 
               17, 10, 17.97 );
  or
  my @data = ( [2, 15, 18.10] , [6, 19, 0.10], 
               [12, 17, 12.92], [17, 10, 17.97], );
  or
  my @data = ( { x =&gt; 2,  y =&gt; 15, z =&gt; 18.10 },
               { x =&gt; 6,  y =&gt; 19, z =&gt; 0.10 },
               { x =&gt; 12, y =&gt; 17, z =&gt; 12.92 },
               { x =&gt; 17, y =&gt; 10, z =&gt; 17.97 },
             )
  $graph-&gt;add_data({
    'data' =&gt; \@data_cpu,
    'title' =&gt; 'CPU',
  });
</pre>
<p>This method allows you to add data to the graph object. The data are expected to be either a list of scalars (in which case pairs of elements are taken to be X,Y pairs) or a list of array references. In the latter case, the first two elements in each referenced array are taken to be X and Y, and the optional third element (if present) is used as the text to display for that point for show_data_values and rollover_values; otherwise the Y value itself is displayed. It can be called several times to add more data sets in.</p> <h3><b>clear_data()</b></h3>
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
<dt><b>height()</b></dt> 
<dd>Set the height of the graph box, this is the total height of the SVG box created - not the graph it self which auto scales to fix the space.</dd> 
<dt><b>width()</b></dt> 
<dd>Set the width of the graph box, this is the total width of the SVG box created - not the graph it self which auto scales to fix the space.</dd> 
<dt><b>compress()</b></dt> 
<dd>Whether or not to compress the content of the SVG file (Compress::Zlib required).</dd> 
<dt><b>tidy()</b></dt> 
<dd>Whether or not to tidy the content of the SVG file (XML::Tidy required).</dd> 
<dt><b>style_sheet()</b></dt> 
<dd>Set the path to an external stylesheet, set to '' if you want to revert back to using the default internal version. <p>Set to &quot;inline:&lt;style&gt;...&lt;/style&gt;&quot; with your CSS in between the tags. You can thus override the default style without requireing an external URL.</p> <p>The default stylesheet handles up to 12 data sets. All data series over the 12th will have no style and be in black. If you have over 12 data sets you can assign them all random colors (see the <b>random_color()</b> method) or create your own stylesheet and add the additional settings for the extra data sets.</p> <p>To create an external stylesheet create a graph using the default internal version and copy the stylesheet section to an external file and edit from there.</p> </dd> 
<dt><b>random_colors()</b></dt> 
<dd>Use random colors in the internal stylesheet.</dd> 
<dt><b>show_data_values()</b></dt> 
<dd>Show the value of each element of data on the graph (or optionally a user-defined label; see add_data).</dd> 
<dt><b>rollover_values()</b></dt> 
<dd>Shows data values and data points when the mouse is over the point. Used in combination with show_data_values.</dd> 
<dt><b>data_value_format()</b></dt> 
<dd>Format specifier to for data values (as per printf).</dd> 
<dt><b>max_x_span()</b></dt> 
<dd>Maximum span for a line between data points on the X-axis. If this span is exceeded, the points are not connected. This is useful for skipping missing data sections. If you set this value to something smaller than 0 (e.g. -1), you will get an XY scatter plot with no line joining the data points.</dd> 
<dt><b>stacked()</b></dt> 
<dd>Accumulates each data set. (i.e. Each point increased by sum of all previous series at same point). Default is 0, set to '1' to show.</dd> 
<dt><b>min_yscale_value()</b></dt> 
<dd>The point at which the Y axis starts, defaults to '0', if set to '' it will default to the minimum data value.</dd> 
<dt><b>max_yscale_value()</b></dt> 
<dd>The point at which the Y axis ends, if set to '' it will default to the maximum data value.</dd> 
<dt><b>yscale_divisions()</b></dt> 
<dd>This defines the gap between markers on the Y axis, default is a 10th of the range, e.g. you will have 10 markers on the Y axis. NOTE: do not set this too low - you are limited to 999 markers, after that the graph won't generate.</dd> 
<dt><b>show_x_labels()</b></dt> 
<dd>Whether to show labels on the X axis or not, defaults to 1, set to '0' if you want to turn them off.</dd> 
<dt><b>show_y_labels()</b></dt> 
<dd>Whether to show labels on the Y axis or not, defaults to 1, set to '0' if you want to turn them off.</dd> 
<dt><b>y_label_format()</b></dt> 
<dd>Format string for presenting the Y axis labels (as per printf).</dd> 
<dt><b>xscale_divisions()</b></dt> 
<dd>This defines the gap between markers on the X axis. Default is the entire range (only start and end axis labels).</dd> 
<dt><b>stagger_x_labels()</b></dt> 
<dd>This puts the labels at alternative levels so if they are long field names they will not overlap so easily. Default it '0', to turn on set to '1'.</dd> 
<dt><b>rotate_x_labels()</b></dt> 
<dd>This turns the X axis labels by 90 degrees. Default it '0', to turn on set to '1'.</dd> 
<dt><b>min_xscale_value()</b></dt> 
<dd>This sets the minimum X value. Any data points before this value will not be shown.</dd> 
<dt><b>max_xscale_value()</b></dt> 
<dd>This sets the maximum X value. Any data points after this value will not be shown.</dd> 
<dt><b>show_x_title()</b></dt> 
<dd>Whether to show the title under the X axis labels, default is 0, set to '1' to show.</dd> 
<dt><b>x_title()</b></dt> 
<dd>What the title under X axis should be, e.g. 'Parameter X'.</dd> 
<dt><b>show_y_title()</b></dt> 
<dd>Whether to show the title under the Y axis labels, default is 0, set to '1' to show.</dd> 
<dt><b>y_title()</b></dt> 
<dd>What the title under Y axis should be, e.g. 'Sales in thousands'.</dd> 
<dt><b>show_graph_title()</b></dt> 
<dd>Whether to show a title on the graph, default is 0, set to '1' to show.</dd> 
<dt><b>graph_title()</b></dt> 
<dd>What the title on the graph should be.</dd> 
<dt><b>show_graph_subtitle()</b></dt> 
<dd>Whether to show a subtitle on the graph, default is 0, set to '1' to show.</dd> 
<dt><b>graph_subtitle()</b></dt> 
<dd>What the subtitle on the graph should be.</dd> 
<dt><b>key()</b></dt> 
<dd>Whether to show a key, defaults to 0, set to '1' if you want to show it.</dd> 
<dt><b>key_position()</b></dt> 
<dd>Where the key should be positioned, defaults to 'right', set to 'bottom' if you want to move it.</dd> 
<dt>x_label_formatter ()</dt> 
<dd>A callback subroutine which will format a label on the x axis. For example:  <pre>    $graph-&gt;x_label_formatter( sub { return '$' . $_[0] } );
    </pre> </dd> 
<dt><b>y_label_formatter()</b></dt> 
<dd>A callback subroutine which will format a label on the y axis. For example:  <pre>    $graph-&gt;y_label_formatter( sub { return '$' . $_[0] } );
    </pre> </dd> 
<dt><b>bubble_fill()</b></dt> 
<dd>This is a floating number from 0 to 1 and determins how opaque the bubbles are. Default: 0.4</dd> 
<dt><b>bubble_border_stroke()</b></dt> 
<dd>Whether to show a 1px border stroke around the bubble.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For examples look at the project home page http://leo.cuckoo.org/projects/SVG-TT-Graph/</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>SVG::TT::Graph, SVG::TT::Graph::Line, SVG::TT::Graph::Bar, SVG::TT::Graph::BarHorizontal, SVG::TT::Graph::BarLine, SVG::TT::Graph::Pie, Compress::Zlib, XML::Tidy</p>
