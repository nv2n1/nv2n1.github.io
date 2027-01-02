---
title: "SVG::TT::Graph::BarLine(3)"
name: "svg-tt-graph-barline"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-tt-graph-barline/"
description: "SVG::TT::Graph::BarLine – Create presentation quality SVG bar-line graphs easily"
---

<p>SVG::TT::Graph::BarLine – Create presentation quality SVG bar-line graphs easily</p> <h2>SYNOPSIS</h2>
<pre><code>  use SVG::TT::Graph::BarLine;
  my @fields = qw(Jan Feb Mar);
  my @data_sales_02 = qw(12 45 21);
  my @data_sales_03 = (24, 55, 61);
  my $graph = SVG::TT::Graph::BarLine-&gt;new({
    'height' =&gt; '500',
    'width'  =&gt; '300',
    'fields' =&gt; \@fields,
  });
  $graph-&gt;add_data({
    'data'  =&gt; \@data_sales_02,
    'title' =&gt; 'Sales 2002',
  });
  $graph-&gt;add_data({
    'data'  =&gt; \@data_sales_03,
    'title' =&gt; 'Sales 2003',
  });
  print "Content-type: image/svg+xml\n\n";
  print $graph-&gt;burn();</code></pre><h2>DESCRIPTION</h2>
<p>This object aims to allow you to easily create high quality SVG bar graphs. You can either use the default style sheet or supply your own. Either way there are many options which can be configured to give you control over how the graph is generated - with or without a key, data elements at each point, title, subtitle etc.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  use SVG::TT::Graph::BarLine;
  # Field names along the X axis
  my @fields = qw(Jan Feb Mar);
  my $graph = SVG::TT::Graph::BarLine-&gt;new({
    # Required
    'fields'                           =&gt; \@fields,
    # Optional - defaults shown
    'height'                           =&gt; '500',
    'width'                            =&gt; '300',
    'show_data_values'                 =&gt; 1,
    'scale_divisions'                  =&gt; '',
    'min_scale_value'                  =&gt; '0',
    'bar_gap'                          =&gt; 1,
    'show_x_labels'                    =&gt; 1,
    'stagger_x_labels'                 =&gt; 0,
    'rotate_x_labels'                  =&gt; 0,
    'show_y_labels'                    =&gt; 1,
    'scale_integers'                   =&gt; 0,
    'show_secondary_y_labels'          =&gt; 1,
    'y_label_formatter'                =&gt; sub { return @_ },
    'x_label_formatter'                =&gt; sub { return @_ },
    'show_path_title'                  =&gt; 0,
    'show_title_fields'                =&gt; 0,
    'show_x_title'                     =&gt; 0,
    'x_title'                          =&gt; 'X Field names',
    'show_y_title'                     =&gt; 0,
    'show_secondary_y_title'           =&gt; 0,
    'y_title_text_direction'           =&gt; 'bt',
    'secondary_y_title_text_direction' =&gt; 'bt',
    'y_title'                          =&gt; 'Y Scale',
    'secondary_y_title'                =&gt; 'Y Scale 2',
    'show_graph_title'                 =&gt; 0,
    'graph_title'                      =&gt; 'Graph Title',
    'show_graph_subtitle'              =&gt; 0,
    'graph_subtitle'                   =&gt; 'Graph Sub Title',
    'key'                              =&gt; 0,
    'key_position'                     =&gt; 'right',
    # Stylesheet defaults
    'style_sheet'                      =&gt; '/includes/graph.css', # internal stylesheet
    'random_colors'                    =&gt; 0,
  });
</pre>
<p>The constructor takes a hash reference, fields (the names for each field on the X axis) MUST be set, all other values are defaulted to those shown above - with the exception of style_sheet which defaults to using the internal style sheet.</p> <h3><b>add_data()</b></h3>
<pre>  my @data_sales_02 = qw(12 45 21);
  $graph-&gt;add_data({
    'data' =&gt; \@data_sales_02,
    'title' =&gt; 'Sales 2002',
  });
</pre>
<p>This method allows you to add data to the graph object. It can be called several times to add more data sets in, but the likelihood is you should be using SVG::TT::Graph::Line as it won't look great!</p> <h3><b>clear_data()</b></h3>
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
<dd>Set the path to an external stylesheet, set to '' if you want to revert back to using the defaut internal version. <p>Set to &quot;inline:&lt;style&gt;...&lt;/style&gt;&quot; with your CSS in between the tags. You can thus override the default style without requireing an external URL.</p> <p>The default stylesheet handles up to 12 data sets. All data series over the 12th will have no style and be in black. If you have over 12 data sets you can assign them all random colors (see the <b>random_color()</b> method) or create your own stylesheet and add the additional settings for the extra data sets.</p> <p>To create an external stylesheet create a graph using the default internal version and copy the stylesheet section to an external file and edit from there.</p> </dd> 
<dt><b>random_colors()</b></dt> 
<dd>Use random colors in the internal stylesheet</dd> 
<dt><b>show_data_values()</b></dt> 
<dd>Show the value of each element of data on the graph</dd> 
<dt><b>bar_gap()</b></dt> 
<dd>Whether to have a gap between the bars or not, default is '1', set to '0' if you don't want gaps.</dd> 
<dt><b>show_x_labels()</b></dt> 
<dd>Whether to show labels on the X axis or not, defaults to 1, set to '0' if you want to turn them off.</dd> 
<dt><b>stagger_x_labels()</b></dt> 
<dd>This puts the labels at alternative levels so if they are long field names they will not overlap so easily. Default it '0', to turn on set to '1'.</dd> 
<dt><b>rotate_x_labels()</b></dt> 
<dd>This turns the X axis labels by 90 degrees. Default it '0', to turn on set to '1'.</dd> 
<dt><b>show_y_labels()</b></dt> 
<dd>Whether to show labels on the Y axis or not, defaults to 1, set to '0' if you want to turn them off.</dd> 
<dt><b>scale_integers()</b></dt> 
<dd>Ensures only whole numbers are used as the scale divisions. Default it '0', to turn on set to '1'. This has no effect if scale divisions are less than 1.</dd> 
<dt><b>show_secondary_y_labels()</b></dt> 
<dd>Whether to show labels on the right hand side Y axis or not, defaults to 1, set to '0' if you want to turn them off.</dd> 
<dt><b>min_scale_value()</b></dt> 
<dd>The point at which the Y axis starts, defaults to '0', if set to '' it will default to the minimum data value.</dd> 
<dt><b>scale_divisions()</b></dt> 
<dd>This defines the gap between markers on the Y axis, default is a 10th of the max_value, e.g. you will have 10 markers on the Y axis. NOTE: do not set this too low - you are limited to 999 markers, after that the graph won't generate.</dd> 
<dt><b>show_x_title()</b></dt> 
<dd>Whether to show the title under the X axis labels, default is 0, set to '1' to show.</dd> 
<dt><b>x_title()</b></dt> 
<dd>What the title under X axis should be, e.g. 'Months'.</dd> 
<dt><b>show_y_title()</b></dt> 
<dd>Whether to show the title on the left hand side Y axis, default is 0, set to '1' to show.</dd> 
<dt><b>show_secondary_y_title()</b></dt> 
<dd>Whether to show the title on the right hand side Y axis, default is 0, set to '1' to show.</dd> 
<dt><b>y_title_text_direction()</b></dt> 
<dd>Aligns writing mode for Y axis label. Defaults to 'bt' (Bottom to Top). Change to 'tb' (Top to Bottom) to reverse.</dd> 
<dt><b>secondary_y_title_text_direction()</b></dt> 
<dd>Aligns writing mode for right hand Y axis label. Defaults to 'bt' (Bottom to Top). Change to 'tb' (Top to Bottom) to reverse.</dd> 
<dt><b>y_title()</b></dt> 
<dd>What the title under Y axis should be, e.g. 'Sales in thousands'.</dd> 
<dt><b>secondary_y_title()</b></dt> 
<dd>What the title on the right hand side Y axis should be, e.g. 'Number of deals'.</dd> 
<dt><b>show_graph_title()</b></dt> 
<dd>Whether to show a title on the graph, defaults to 0, set to '1' to show.</dd> 
<dt><b>graph_title()</b></dt> 
<dd>What the title on the graph should be.</dd> 
<dt><b>show_graph_subtitle()</b></dt> 
<dd>Whether to show a subtitle on the graph, defaults to 0, set to '1' to show.</dd> 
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
<dt><b>show_path_title()</b></dt> 
<dd>Whether to add the title attribute to the data path tags, which will show &quot;tooltips&quot; when hovering over the bar area.</dd> 
<dt><b>show_title_fields()</b></dt> 
<dd>Whether to show field values as title elements in path tag, defaults to 0, set to '1' to turn on. Suggest on single add_data graphs, for overlapping graphs leave off to see the title value used in the add_data call.</dd>
</dl> <h2>EXAMPLES</h2>
<p>For examples look at the project home page http://leo.cuckoo.org/projects/SVG-TT-Graph/</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>SVG::TT::Graph, SVG::TT::Graph::Line, SVG::TT::Graph::Bar, SVG::TT::Graph::BarHorizontal, SVG::TT::Graph::Pie, SVG::TT::Graph::TimeSeries, SVG::TT::Graph::XY, Compress::Zlib, XML::Tidy</p>
