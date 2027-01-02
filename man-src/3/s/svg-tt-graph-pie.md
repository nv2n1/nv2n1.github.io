---
title: "SVG::TT::Graph::Pie(3)"
name: "svg-tt-graph-pie"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg-tt-graph-pie/"
description: "SVG::TT::Graph::Pie – Create presentation quality SVG pie graphs easily"
---

<p>SVG::TT::Graph::Pie – Create presentation quality SVG pie graphs easily</p> <h2>SYNOPSIS</h2>
<pre><code>  use SVG::TT::Graph::Pie;
  my @fields = qw(Jan Feb Mar);
  my @data_sales_02 = qw(12 45 21);
  my $graph = SVG::TT::Graph::Pie-&gt;new({
    'height' =&gt; '500',
    'width'  =&gt; '300',
    'fields' =&gt; \@fields,
  });
  $graph-&gt;add_data({
    'data'  =&gt; \@data_sales_02,
    'title' =&gt; 'Sales 2002',
  });
  print "Content-type: image/svg+xml\n\n";
  print $graph-&gt;burn();</code></pre><h2>DESCRIPTION</h2>
<p>This object aims to allow you to easily create high quality SVG pie graphs. You can either use the default style sheet or supply your own. Either way there are many options which can be configured to give you control over how the graph is generated - with or without a key, display percent on pie chart, title, subtitle etc.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre>  use SVG::TT::Graph::Pie;
  # Field names along the X axis
  my @fields = qw(Jan Feb Mar);
  my $graph = SVG::TT::Graph::Pie-&gt;new({
    # Required
    'fields'                  =&gt; \@fields,
    # Optional - defaults shown
    'height'                  =&gt; '500',
    'width'                   =&gt; '300',
    'show_graph_title'        =&gt; 0,
    'graph_title'             =&gt; 'Graph Title',
    'show_graph_subtitle'     =&gt; 0,
    'graph_subtitle'          =&gt; 'Graph Sub Title',
    'show_shadow'             =&gt; 1,
    'shadow_size'             =&gt; 1,
    'shadow_offset'           =&gt; 15,
    'key_placement'           =&gt; 'R',
    # data by pie chart wedges:
    'show_data_labels'        =&gt; 0,
    'show_actual_values'      =&gt; 0,
    'show_percent'            =&gt; 1,
    'rollover_values'         =&gt; 0,
    'show_path_title'         =&gt; 0,
    'show_title_fields'       =&gt; 0,
    # data on key:
    'show_key_data_labels'    =&gt; 1,
    'show_key_actual_values'  =&gt; 1,
    'show_key_percent'        =&gt; 0,
    'expanded'                =&gt; 0,
    'expand_greatest'         =&gt; 0,
    # Stylesheet defaults
    'style_sheet'             =&gt; '/includes/graph.css', # internal stylesheet
    'style_sheet_field_names' =&gt; 0,
    'random_colors'           =&gt; 0,
  });
</pre>
<p>The constructor takes a hash reference, fields (the name for each slice on the pie) MUST be set, all other values are defaulted to those shown above - with the exception of style_sheet which defaults to using the internal style sheet.</p> <h3><b>add_data()</b></h3>
<pre>  my @data_sales_02 = qw(12 45 21);
  $graph-&gt;add_data({
    'data' =&gt; \@data_sales_02,
    'title' =&gt; 'Sales 2002',
  });
</pre>
<p>This method allows you to add data to the graph object, only the first data set added will be used!</p> <h3><b>clear_data()</b></h3>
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
<dt><b>style_sheet_field_names()</b></dt> 
<dd>If you use the <b>style_sheet_field_names()</b> option then you can use the field names within your stylesheet. This allows consistent use of styles. The names should be:</dd>
</dl> <dl> 
<dt>&lt;field&gt;_dataPoint</dt> 
 
<dt>&lt;field&gt;_key</dt> 

</dl> 
<dl> 
<dt><b>show_graph_title()</b></dt> 
<dd>Whether to show a title on the graph, default is '0'.</dd> 
<dt><b>graph_title()</b></dt> 
<dd>What the title on the graph should be.</dd> 
<dt><b>show_graph_subtitle()</b></dt> 
<dd>Whether to show a subtitle on the graph, default is '0'.</dd> 
<dt><b>graph_subtitle()</b></dt> 
<dd>What the subtitle on the graph should be.</dd> 
<dt><b>show_shadow()</b></dt> 
<dd>Turn the shadow on and off, default to '1', set to '0' if you don't want it. It is automatically turned off if you extract one section of the pie.</dd> 
<dt><b>shadow_size()</b></dt> 
<dd>Size of the shadow if shown, measured as percentage of pie chart radius, default of 1 being the same size as the pie.</dd> 
<dt><b>shadow_offset()</b></dt> 
<dd>Offset (in pixels) of shadow to bottom-right in relation to the center of the pie chart.</dd> 
<dt><b>key()</b></dt> 
<dd>Whether to show a key, defaults to 0, set to '1' if you want to show it.</dd> 
<dt><b>key_placement()</b></dt> 
<dd>Defaults to 'R' - right, can be 'R', 'L', 'T' or 'B'.</dd> 
<dt><b>show_data_labels()</b></dt> 
<dd>Show label on pie chart, defaults to '0', can be set to '1'.</dd> 
<dt><b>show_actual_values()</b></dt> 
<dd>Show values on pie chart, defaults to '0', can be set to '1'.</dd> 
<dt><b>show_percent()</b></dt> 
<dd>Show percent (rounded) on the pie chart, defaults to '1', can be set to '0'.</dd> 
<dt><b>rollover_values()</b></dt> 
<dd>Shows data field and value when the mouse is over a piechart wedge.</dd> 
<dt><b>show_path_title()</b></dt> 
<dd>Whether to add the title attribute to the data path tags, which will show &quot;tooltips&quot; when hovering over the bar area.</dd> 
<dt><b>show_title_fields()</b></dt> 
<dd>Whether to show field values as title elements in path tag, defaults to 0, set to '1' to turn on. Suggest on single add_data graphs, for overlapping graphs leave off to see the title value used in the add_data call.</dd> 
<dt><b>show_key_data_labels()</b></dt> 
<dd>Show label on the key, defaults to '1', can be set to '0'.</dd> 
<dt><b>show_key_actual_values()</b></dt> 
<dd>Show value on the key, defaults to '1', can be set to '0'.</dd> 
<dt><b>show_key_percent()</b></dt> 
<dd>Show percent (rounded) on the key, defaults to '0', can be set to '1'.</dd> 
<dt><b>expanded()</b></dt> 
<dd>All slices of pie are exploded out, defaults to '0'. Do not set to '1' if you are going to use <b>expanded_greatest()</b>.</dd> 
<dt><b>expand_greatest()</b></dt> 
<dd>The largest slice of pie is exploded out from the pie, defaults to '0'. Useful if you are only showing the percentages (which are rounded) but still want to visually show which slice was largest. <p>Do not set to '1' if you are going to use <b>expanded()</b>.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>For examples look at the project home page http://leo.cuckoo.org/projects/SVG-TT-Graph/</p> <h2>EXPORT</h2>
<p>None by default.</p> <h2>SEE ALSO</h2>
<p>SVG::TT::Graph, SVG::TT::Graph::Line, SVG::TT::Graph::Bar, SVG::TT::Graph::BarHorizontal, SVG::TT::Graph::BarLine, SVG::TT::Graph::TimeSeries, SVG::TT::Graph::XY, Compress::Zlib, XML::Tidy</p>
