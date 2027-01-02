---
title: "GD::Graph(3)"
name: "gd-graph"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-graph/"
description: "GD::Graph – Graph Plotting Module for Perl 5"
---

<p>GD::Graph – Graph Plotting Module for Perl 5</p> <h2>SYNOPSIS</h2>
<pre><code>use GD::Graph::moduleName;</code></pre><h2>DESCRIPTION</h2>
<p><b>GD::Graph</b> is a <i>perl5</i> module to create charts using the GD module. The following classes for graphs with axes are defined:</p>
<dl> 
<dt>&quot;GD::Graph::lines&quot;</dt> 
<dd>Create a line chart.</dd> 
<dt>&quot;GD::Graph::bars&quot; and &quot;GD::Graph::hbars&quot;</dt> 
<dd>Create a bar chart with vertical or horizontal bars.</dd> 
<dt>&quot;GD::Graph::points&quot;</dt> 
<dd>Create an chart, displaying the data as points.</dd> 
<dt>&quot;GD::Graph::linespoints&quot;</dt> 
<dd>Combination of lines and points.</dd> 
<dt>&quot;GD::Graph::area&quot;</dt> 
<dd>Create a graph, representing the data as areas under a line.</dd> 
<dt>&quot;GD::Graph::mixed&quot;</dt> 
<dd>Create a mixed type graph, any combination of the above. At the moment this is fairly limited. Some of the options that can be used with some of the individual graph types won't work very well. Bar graphs drawn after lines or points graphs may obscure the earlier data, and specifying bar_width will not produce the results you probably expected.</dd>
</dl>
<p>Additional types:</p>
<dl> 
<dt>&quot;GD::Graph::pie&quot;</dt> 
<dd>Create a pie chart.</dd>
</dl> <h2>DISTRIBUTION STATUS</h2> <h3>2023 Update</h3>
<p>This new release fixes some tests that started to fail based on changes in dependencies. We hope this gets all tests passing again so users can install cleanly.</p>
<p>The new active repo is here: &lt;https://github.com/bestpractical/gdgraph&gt;.</p>
<p>You can continue to use &lt;https://rt.cpan.org&gt; for bug reports.</p> <h3>Status from 2013</h3>
<p>Distribution has no releases since 2007. It has new maintainer starting of 1.45 and my plan is to keep modules backwards compatible as much as possible, fix bugs with test cases, apply patches and release new versions to the CPAN.</p>
<p>I got repository from Martien without Benjamin's work, Benjamin couldn't find his repository, so everything else is imported from CPAN and BackPAN. Now it's all on github &lt;https://github.com/ruz/GDGraph&gt;. May be at some point Benjamin will find his VCS backup and we can restore full history.</p>
<p>Release 1.44_01 (development release) was released in 2007 by Benjamin, but never made into production version. This dev version contains very nice changes (truecolor, anti-aliasing and alpha support), but due to nature of how GD and GD::Graph works authors had to add third optional argument (truecolor) to all constructors in GD::Graph modules. I think that this should be and can be adjusted to receive named arguments in constructor and still be backwards compatible. If you were using that dev release and want to fast forward inclusion of this work into production release then contact ruz@cpan.org</p>
<p>Martien also has changes in his repository that were never published to CPAN. These are smaller and well isolated, so I can merge them faster.</p>
<p>My goal at this moment is to merge existing versions together, get rid of CVS reminders, do some repo cleanup, review existing tickets on rt.cpan.org. Join if you want to help.</p> <h2>EXAMPLES</h2>
<p>See the samples directory in the distribution, and read the Makefile there.</p> <h2>USAGE</h2>
<p>Fill an array of arrays with the x values and the values of the data sets. Make sure that every array is the same size, otherwise <i>GD::Graph</i> will complain and refuse to compile the graph.</p>

<pre>  @data = ( 
    [&quot;1st&quot;,&quot;2nd&quot;,&quot;3rd&quot;,&quot;4th&quot;,&quot;5th&quot;,&quot;6th&quot;,&quot;7th&quot;, &quot;8th&quot;, &quot;9th&quot;],
    [    1,    2,    5,    6,    3,  1.5,    1,     3,     4],
    [ sort { $a &lt;=&gt; $b } (1, 2, 5, 6, 3, 1.5, 1, 3, 4) ]
  );
</pre>
<p>If you don't have a value for a point in a certain dataset, you can use <b>undef</b>, and the point will be skipped.</p>
<p>Create a new <i>GD::Graph</i> object by calling the <i>new</i> method on the graph type you want to create (<i>chart</i> is <i>bars</i>, <i>hbars</i>, <i>lines</i>, <i>points</i>, <i>linespoints</i>, <i>mixed</i> or <i>pie</i>).</p>

<pre>  my $graph = GD::Graph::chart-&gt;new(400, 300);
</pre>
<p>Set the graph options.</p>

<pre>  $graph-&gt;set( 
      x_label           =&gt; 'X Label',
      y_label           =&gt; 'Y label',
      title             =&gt; 'Some simple graph',
      y_max_value       =&gt; 8,
      y_tick_number     =&gt; 8,
      y_label_skip      =&gt; 2 
  ) or die $graph-&gt;error;
</pre>
<p>and plot the graph.</p>

<pre>  my $gd = $graph-&gt;plot(\@data) or die $graph-&gt;error;
</pre>
<p>Then do whatever your current version of GD allows you to do to save the file. For versions of GD older than 1.19 (or more recent than 2.15), you'd do something like:</p>

<pre>  open(IMG, '&gt;file.gif') or die $!;
  binmode IMG;
  print IMG $gd-&gt;gif;
  close IMG;
</pre>
<p>and for newer versions (1.20 and up) you'd write</p>

<pre>  open(IMG, '&gt;file.png') or die $!;
  binmode IMG;
  print IMG $gd-&gt;png;
</pre>
<p>or</p>

<pre>  open(IMG, '&gt;file.gd2') or die $!;
  binmode IMG;
  print IMG $gd-&gt;gd2;
</pre>
<p>Then there's also of course the possibility of using a shorter version (for each of the export functions that GD supports):</p>

<pre>  print IMG $graph-&gt;plot(\@data)-&gt;gif;
  print IMG $graph-&gt;plot(\@data)-&gt;png;
  print IMG $graph-&gt;plot(\@data)-&gt;gd;
  print IMG $graph-&gt;plot(\@data)-&gt;gd2;
</pre>
<p>If you want to write something that doesn't require your code to 'know' whether to use gif or png, you could do something like:</p>

<pre>  if ($gd-&gt;can('png')) { # blabla }
</pre>
<p>or you can use the convenience method &quot;export_format&quot;:</p>

<pre>  my $format = $graph-&gt;export_format;
  open(IMG, &quot;&gt;file.$format&quot;) or die $!;
  binmode IMG;
  print IMG $graph-&gt;plot(\@data)-&gt;$format();
  close IMG;
</pre>
<p>or for CGI programs:</p>

<pre>  use CGI qw(:standard);
  #...
  my $format = $graph-&gt;export_format;
  print header(&quot;image/$format&quot;);
  binmode STDOUT;
  print $graph-&gt;plot(\@data)-&gt;$format();
</pre>
<p>(the parentheses after $format are necessary, to help the compiler decide that you mean a method name there)</p>
<p>See under &quot;SEE ALSO&quot; for references to other documentation, especially the FAQ.</p> <h2>METHODS</h2> <h3>Methods for all graphs</h3>
<dl> 
<dt>GD::Graph::chart-&gt;new([width,height])</dt> 
<dd>Create a new object $graph with optional width and height. Default width = 400, default height = 300. <i>chart</i> is either <i>bars</i>, <i>lines</i>, <i>points</i>, <i>linespoints</i>, <i>area</i>, <i>mixed</i> or <i>pie</i>.</dd> 
<dt>$graph-&gt;set_text_clr(<i>colour name</i>)</dt> 
<dd>Set the colour of the text. This will set the colour of the titles, labels, and axis labels to <i>colour name</i>. Also see the options <i>textclr</i>, <i>labelclr</i> and <i>axislabelclr</i>.</dd> 
<dt>$graph-&gt;set_title_font(font specification)</dt> 
<dd>Set the font that will be used for the title of the chart. See &quot;FONTS&quot;.</dd> 
<dt>$graph-&gt;plot(<i>\@data</i>)</dt> 
<dd>Plot the chart, and return the GD::Image object.</dd> 
<dt>$graph-&gt;set(attrib1 =&gt; value1, attrib2 =&gt; value2 ...)</dt> 
<dd>Set chart options. See OPTIONS section.</dd> 
<dt>$graph-&gt;get(attrib1, attrib2)</dt> 
<dd>Returns a list of the values of the attributes. In scalar context returns the value of the first attribute only.</dd> 
<dt>$graph-&gt;<b>gd()</b></dt> 
<dd>Get the GD::Image object that is going to be used to draw on. You can do this either before or after calling the plot method, to do your own drawing. <p><b>Note:</b> as of the current version, this GD::Image object will always be palette-based, even if the installed version of GD supports true-color images.</p> <p>Note also that if you draw on the GD::Image object before calling the plot method, you are responsible for making sure that the background colour is correct and for setting transparency.</p> </dd> 
<dt>$graph-&gt;<b>export_format()</b></dt> 
<dd>Query the export format of the GD library in use. In scalar context, it returns 'gif', 'png' or undefined, which is sufficient for most people's use. In a list context, it returns a list of all the formats that are supported by the current version of GD. It can be called as a class or object method</dd> 
<dt>$graph-&gt;<b>can_do_ttf()</b></dt> 
<dd>Returns true if the current GD library supports TrueType fonts, False otherwise. Can also be called as a class method or static method.</dd>
</dl> <h3>Methods for Pie charts</h3>
<dl> 
<dt>$graph-&gt;set_label_font(font specification)</dt> 
 
<dt>$graph-&gt;set_value_font(font specification)</dt> 
<dd>Set the font that will be used for the label of the pie or the values on the pie. See &quot;FONTS&quot;.</dd>
</dl> <h3>Methods for charts with axes.</h3>
<dl> 
<dt>$graph-&gt;set_x_label_font(font specification)</dt> 
 
<dt>$graph-&gt;set_y_label_font(font specification)</dt> 
 
<dt>$graph-&gt;set_x_axis_font(font specification)</dt> 
 
<dt>$graph-&gt;set_y_axis_font(font specification)</dt> 
 
<dt>$graph-&gt;set_values_font(font specification)</dt> 
<dd>Set the font for the x and y axis label, the x and y axis value labels, and for the values printed above the data points. See &quot;FONTS&quot;.</dd> 
<dt>$graph-&gt;get_hotspot($dataset, $point)</dt> 
<dd><b>Experimental</b>: Return a coordinate specification for a point in a dataset. Returns a list. If the point is not specified, returns a list of array references for all points in the dataset. If the dataset is also not specified, returns a list of array references for each data set. See &quot;HOTSPOTS&quot;.</dd> 
<dt>$graph-&gt;get_feature_coordinates($feature_name)</dt> 
<dd><b>Experimental</b>: Return a coordinate specification for a certain feature in the chart. Currently, features that are defined are <i>axes</i>, the coordinates of the rectangle within the axes; <i>x_label</i>, <i>y1_label</i> and <i>y2_label</i>, the labels printed along the axes, with <i>y_label</i> provided as an alias for <i>y1_label</i>; and <i>title</i> which is the title text box. See &quot;HOTSPOTS&quot;.</dd>
</dl> <h2>OPTIONS</h2> <h3>Options for all graphs</h3>
<dl> 
<dt>width, height</dt> 
<dd>The width and height of the canvas in pixels Default: 400 x 300. <b>NB</b> At the moment, these are read-only options. If you want to set the size of a graph, you will have to do that with the <i>new</i> method.</dd> 
<dt>t_margin, b_margin, l_margin, r_margin</dt> 
<dd>Top, bottom, left and right margin of the canvas. These margins will be left blank. Default: 0 for all.</dd> 
<dt>logo</dt> 
<dd>Name of a logo file. Generally, this should be the same format as your version of GD exports images in. Currently, this file may be in any format that GD can import, but please see GD if you use an XPM file and get unexpected results. <p>Default: no logo.</p> </dd> 
<dt>logo_resize, logo_position</dt> 
<dd>Factor to resize the logo by, and the position on the canvas of the logo. Possible values for logo_position are 'LL', 'LR', 'UL', and 'UR'. (lower and upper left and right). Default: 'LR'.</dd> 
<dt>transparent</dt> 
<dd>If set to a true value, the produced image will have the background colour marked as transparent (see also option <i>bgclr</i>). Default: 1.</dd> 
<dt>interlaced</dt> 
<dd>If set to a true value, the produced image will be interlaced. Default: 1. <p><b>Note</b>: versions of GD higher than 2.0 (that is, since GIF support was restored after being removed owing to patent issues) do not support interlacing of GIF images. Support for interlaced PNG and progressive JPEG images remains available using this option.</p> </dd>
</dl> <h3>Colours</h3>
<dl> 
<dt>bgclr, fgclr, boxclr, accentclr, shadowclr</dt> 
<dd>Drawing colours used for the chart: background, foreground (axes and grid), axis box fill colour, accents (bar, area and pie outlines), and shadow (currently only for bars). <p>All colours should have a valid value as described in &quot;COLOURS&quot;, except boxclr, which can be undefined, in which case the box will not be filled.</p> </dd> 
<dt>shadow_depth</dt> 
<dd>Depth of a shadow, positive for right/down shadow, negative for left/up shadow, 0 for no shadow (default). Also see the &quot;shadowclr&quot; and &quot;bar_spacing&quot; options.</dd> 
<dt>labelclr, axislabelclr, legendclr, valuesclr, textclr</dt> 
<dd>Text Colours used for the chart: label (labels for the axes or pie), axis label (misnomer: values printed along the axes, or on a pie slice), legend text, shown values text, and all other text. <p>All colours should have a valid value as described in &quot;COLOURS&quot;.</p> </dd> 
<dt>dclrs (short for datacolours)</dt> 
<dd>This controls the colours for the bars, lines, markers, or pie slices. This should be a reference to an array of colour names as defined in GD::Graph::colour (&quot;perldoc GD::Graph::colour&quot; for the names available).  <pre>    $graph-&gt;set( dclrs =&gt; [ qw(green pink blue cyan) ] );
    </pre> <p>The first (fifth, ninth) data set will be green, the next pink, etc.</p> <p>A colour can be &quot;undef&quot;, in which case the data set will not be drawn. This can be useful for cumulative bar sets where you want certain data series (often the first one) not to show up, which can be used to emulate error bars (see examples 1-7 and 6-3 in the distribution).</p> <p>Default: [ qw(lred lgreen lblue lyellow lpurple cyan lorange) ]</p> </dd> 
<dt>borderclrs</dt> 
<dd>This controls the colours of the borders of the bars data sets. Like dclrs, it is a reference to an array of colour names as defined in GD::Graph::colour. Setting a border colour to &quot;undef&quot; means the border will not be drawn.</dd> 
<dt>cycle_clrs</dt> 
<dd>If set to a true value, bars will not have a colour from &quot;dclrs&quot; per dataset, but per point. The colour sequence will be identical for each dataset. Note that this may have a weird effect if you are drawing more than one data set. If this is set to a value larger than 1 the border colour of the bars will cycle through the colours in &quot;borderclrs&quot;.</dd> 
<dt>accent_treshold</dt> 
<dd>Not really a colour, but it does control a visual aspect: Accents on bars are only drawn when the width of a bar is larger than this number of pixels. Accents inside areas are only drawn when the horizontal distance between points is larger than this number. Default 4</dd>
</dl> <h3>Options for graphs with axes.</h3>
<p>options for <i>bars</i>, <i>lines</i>, <i>points</i>, <i>linespoints</i>, <i>mixed</i> and <i>area</i> charts.</p>
<dl> 
<dt>x_label, y_label</dt> 
<dd>The labels to be printed next to, or just below, the axes. Note that if you use the two_axes option that you need to use y1_label and y2_label.</dd> 
<dt>long_ticks, tick_length</dt> 
<dd>If <i>long_ticks</i> is a true value, ticks will be drawn the same length as the axes. Otherwise ticks will be drawn with length <i>tick_length</i>. if <i>tick_length</i> is negative, the ticks will be drawn outside the axes. Default: long_ticks = 0, tick_length = 4. <p>These attributes can also be set for x and y axes separately with x_long_ticks, y_long_ticks, x_tick_length and y_tick_length.</p> </dd> 
<dt>x_ticks</dt> 
<dd>If <i>x_ticks</i> is a true value, ticks will be drawn for the x axis. These ticks are subject to the values of <i>long_ticks</i> and <i>tick_length</i>. Default: 1.</dd> 
<dt>y_tick_number</dt> 
<dd>Number of ticks to print for the Y axis. Use this, together with <i>y_label_skip</i> to control the look of ticks on the y axis. Default: 5.</dd> 
<dt>y_number_format</dt> 
<dd>This can be either a string, or a reference to a subroutine. If it is a string, it will be taken to be the first argument to a sprintf, with the value as the second argument:  <pre>    $label = sprintf( $s-&gt;{y_number_format}, $value );
    </pre> <p>If it is a code reference, it will be executed with the value as the argument:</p>  <pre>    $label = &amp;{$s-&gt;{y_number_format}}($value);
    </pre> <p>This can be useful, for example, if you want to reformat your values in currency, with the - sign in the right spot. Something like:</p>  <pre>    sub y_format
    {
        my $value = shift;
        my $ret;
        if ($value &gt;= 0)
        {
            $ret = sprintf(&quot;\$%d&quot;, $value * $refit);
        }
        else
        {
            $ret = sprintf(&quot;-\$%d&quot;, abs($value) * $refit);
        }
        return $ret;
    }
    $graph-&gt;set( 'y_number_format' =&gt; \&amp;y_format );
    </pre> <p>(Yes, I know this can be much shorter and more concise)</p> <p>Default: undef.</p> </dd> 
<dt>y1_number_format, y2_number_format</dt> 
<dd>As with <i>y_number_format</i>, these can be either a string, or a reference to a subroutine. These are used as formats for graphs with two y-axis scales so that independent formats can be used. <p>For compatibility purposes, each of these will fall back on <i>y_number_format</i> if not specified.</p> <p>Default: undef for both.</p> </dd> 
<dt>x_label_skip, y_label_skip</dt> 
<dd>Print every <i>x_label_skip</i>th number under the tick on the x axis, and every <i>y_label_skip</i>th number next to the tick on the y axis. Default: 1 for both.</dd> 
<dt>x_last_label_skip</dt> 
<dd>By default, when <i>x_label_skip</i> is set to something higher than 1, the last label on the axis will be printed, even when it doesn't belong to the normal series that should be printed. Setting this to a true value prevents that. <p>For example, when your X values are the months of the year (i.e. Jan - Dec), and you set <i>x_label_skip</i> to 3, the months printed on the axis will be Jan, Apr, Jul, Oct and Dec; even though Dec does not really belong to that sequence. If you do not like the last month to be printed, set <i>x_last_label_skip</i> to a true value.</p> <p>This option has no effect in other circumstances. Also see <i>x_tick_offset</i> for another method to make this look better. Default: 0 for both</p> </dd> 
<dt>x_tick_offset</dt> 
<dd>When <i>x_label_skip</i> is used, this will skip the first <i>x_tick_offset</i> values in the labels before starting to print. Let me give an example. If you have a series of X labels like  <pre>  qw(Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec)
    </pre> <p>and you set <i>x_label_skip</i> to 3, you will see ticks on the X axis for Jan, Apr, Jul, Oct and Dec. This is not always what is wanted. If you set <i>x_tick_offset</i> to 1, you get Feb, May, Aug, Nov and Dec, and if you set it to 2, you get Mar, Jun Sep and Dec, and this last one definitely looks better. A combination of 6 and 5 also works nice for months.</p> <p>Note that the value for <i>x_tick_offset</i> is periodical. This means that it will have the same effect for each integer n in <i>x_tick_offset</i> + n * <i>x_label_skip</i>.</p> <p>Also see <i>x_last_label_skip</i> for another method to influence this.</p> </dd> 
<dt>x_all_ticks</dt> 
<dd>Force a print of all the x ticks, even if x_label_skip is set to a value Default: 0.</dd> 
<dt>x_label_position</dt> 
<dd>Controls the position of the X axis label (title). The value for this should be between 0 and 1, where 0 means aligned to the left, 1 means aligned to the right, and 1/2 means centered. Default: 3/4</dd> 
<dt>y_label_position</dt> 
<dd>Controls the position of both Y axis labels (titles). The value for this should be between 0 and 1, where 0 means aligned to the bottom, 1 means aligned to the top, and 1/2 means centered. Default: 1/2</dd> 
<dt>x_labels_vertical</dt> 
<dd>If set to a true value, the X axis labels will be printed vertically. This can be handy in case these labels get very long. Default: 0.</dd> 
<dt>x_plot_values, y_plot_values</dt> 
<dd>If set to a true value, the values of the ticks on the x or y axes will be plotted next to the tick. Also see <i>x_label_skip,</i> <i>y_label_skip</i>. Default: 1 for both.</dd> 
<dt>box_axis</dt> 
<dd>Draw the axes as a box, if true. Default: 1.</dd> 
<dt>no_axes</dt> 
<dd>Draw no axes at all. If this is set to undef, all axes are drawn. If it is set to 0, the zero axis will be drawn, <i>for bar charts only</i>. If this is set to a true value, no axes will be drawn at all. Value labels on the axes and ticks will also not be drawn, but axis lables are drawn. Default: undef.</dd> 
<dt>two_axes</dt> 
<dd>Use two separate axes for the first and second data set. The first data set will be set against the left axis, the second against the right axis. If more than two data sets are being plotted, the use_axis option should be used to specify which data sets use which axis. <p>Note that if you use this option, that you need to use y1_label and y2_label, instead of just y_label, if you want the two axes to have different labels. The same goes for some other options starting with the letter 'y' and an underscore.</p> <p>Default: 0.</p> </dd> 
<dt>use_axis</dt> 
<dd>If two y-axes are in use and more than two datasets are specified, set this option to an array reference containing a value of 1 or 2 (for the left and right scales respectively) for each dataset being plotted. That is, to plot three datasets with the second on a different scale than the first and third, set this to &quot;[1,2,1]&quot;. <p>Default: [1,2].</p> </dd> 
<dt>zero_axis</dt> 
<dd>If set to a true value, the axis for y values of 0 will always be drawn. This might be useful in case your graph contains negative values, but you want it to be clear where the zero value is. (see also <i>zero_axis_only</i> and <i>box_axes</i>). Default: 0.</dd> 
<dt>zero_axis_only</dt> 
<dd>If set to a true value, the zero axis will be drawn (see <i>zero_axis</i>), and no axis at the bottom of the graph will be drawn. The labels for X values will be placed on the zero axis. Default: 0.</dd> 
<dt>y_max_value, y_min_value</dt> 
<dd>Maximum and minimum value displayed on the y axis. <p>The range (y_min_value..y_max_value) has to include all the values of the data points, or <i>GD::Graph</i> will die with a message.</p> <p>For bar and area graphs, the range (y_min_value..y_max_value) has to include 0. If it doesn't, the values will be adapted before attempting to draw the graph.</p> <p>Default: Computed from data sets.</p> </dd> 
<dt>y1_max_value, y1_min_value, y2_max_value, y2_min_value</dt> 
<dd>Maximum and minimum values for left (y1) and right (y2) axes when <b>two_axes</b> is a true value. Take precedence over y_min_value and y_max_value. <p>By default 0 of the left axis is aligned with 0 of the right axis, it's not true if any of these options is defined.</p> <p>Otherwise behaviour and default values are as with y_max_value and y_min_value.</p> </dd> 
<dt>y_min_range, y1_min_range, y2_min_range</dt> 
<dd>Minimal range between min and max values on y axis that is used to adjust computed y_min_value and y_max_value. <p><b>NOTE</b> that author of the feature implemented this for two_axes case only, patches are wellcome to expand over one y axis.</p> <p>If two_axes is a true value, then y1_min_range and y2_min_range take precedence over y_min_range value.</p> <p>Default: undef</p> </dd> 
<dt>axis_space</dt> 
<dd>This space will be left blank between the axes and the tick value text. Default: 4.</dd> 
<dt>text_space</dt> 
<dd>This space will be left open between text elements and the graph (text elements are title and axis labels. <p>Default: 8.</p> </dd> 
<dt>cumulate</dt> 
<dd>If this attribute is set to a true value, the data sets will be cumulated. This means that they will be stacked on top of each other. A side effect of this is that &quot;overwrite&quot; will be set to a true value. <p>Notes: This only works for bar and area charts at the moment.</p> <p>If you have negative values in your data sets, setting this option might produce odd results. Of course, the graph itself would be quite meaningless.</p> </dd> 
<dt>overwrite</dt> 
<dd>If set to 0, bars of different data sets will be drawn next to each other. If set to 1, they will be drawn in front of each other. Default: 0. <p>Note: Setting overwrite to 2 to produce cumulative sets is deprecated, and may disappear in future versions of GD::Graph. Instead see the &quot;cumulate&quot; attribute.</p> </dd> 
<dt>correct_width</dt> 
<dd>If this is set to a true value and &quot;x_tick_number&quot; is false, then the width of the graph (or the height for rotated graphs like &quot;GD::Graph::hbar&quot;) will be recalculated to make sure that each data point is exactly an integer number of pixels wide. You probably never want to fiddle with this. <p>When this value is true, you will need to make sure that the number of data points is smaller than the number of pixels in the plotting area of the chart. If you get errors saying that your horizontal size if too small, you may need to manually switch this off, or consider using something else than a bar type for your chart.</p> <p>Default: 1 for bar, calculated at runtime for mixed charts, 0 for others.</p> </dd>
</dl> <h3>Plotting data point values with the data point</h3>
<p>Sometimes you will want to plot the value of a data point or bar above the data point for clarity. GD::Graph allows you to control this in a generic manner, or even down to the single point.</p>
<dl> 
<dt>show_values</dt> 
<dd>Set this to 1 to display the value of each data point above the point or bar itself. No effort is being made to ensure that there is enough space for the text. <p>Set this to a GD::Graph::Data object, or an array reference of the same shape, with the same dimensions as your data object that you pass in to the plot method. The reason for this option is that it allows you to make a copy of your data set, and selectively set points to &quot;undef&quot; to disable plotting of them.</p>  <pre>  my $data = GD::Graph::Data-&gt;new( 
    [ [ 'A', 'B', 'C' ], [ 1, 2, 3 ], [ 11, 12, 13 ] ]);
  my $values = $data-&gt;copy;
  $values-&gt;set_y(1, 1, undef);
  $values-&gt;set_y(2, 0, undef);
  $graph-&gt;set(show_values =&gt; $values);
  $graph-&gt;plot($data);
    </pre> <p>Default: 0.</p> </dd> 
<dt>values_vertical</dt> 
<dd>If set to a true value, the values will be printed vertically, instead of horizontally. This can be handy if the values are long numbers. Default: 0.</dd> 
<dt>values_space</dt> 
<dd>Space to insert between the data point and the value to print. Default: 4.</dd> 
<dt>values_format</dt> 
<dd>How to format the values for display. See y_number_format for more information. Default: undef.</dd> 
<dt>hide_overlapping_values</dt> 
<dd>If set to a true value, the values that goes out of graph space are hidden. Option is <b>EXPERIMENTAL</b>, works only for bars, text still can overlap with other bars and labels, most useful only with text in the same direction as bars. Default: undef</dd>
</dl> <h3>Options for graphs with a numerical X axis</h3>
<p>First of all: GD::Graph does <b>not</b> support numerical x axis the way it should. Data for X axes should be equally spaced. That understood: There is some support to make the printing of graphs with numerical X axis values a bit better, thanks to Scott Prahl. If the option &quot;x_tick_number&quot; is set to a defined value, GD::Graph will attempt to treat the X data as numerical.</p>
<p>Extra options are:</p>
<dl> 
<dt>x_tick_number</dt> 
<dd>If set to <i>'auto'</i>, GD::Graph will attempt to format the X axis in a nice way, based on the actual X values. If set to a number, that's the number of ticks you will get. If set to undef, GD::Graph will treat X data as labels. Default: undef.</dd> 
<dt>x_min_value, x_max_value</dt> 
<dd>The minimum and maximum value to use for the X axis. Default: computed.</dd> 
<dt>x_min_range</dt> 
<dd>Minimal range of x axis. <p>Default: undef</p> </dd> 
<dt>x_number_format</dt> 
<dd>See y_number_format</dd> 
<dt>x_label_skip</dt> 
<dd>See y_label_skip</dd>
</dl> <h3>Options for graphs with bars</h3>
<dl> 
<dt>bar_width</dt> 
<dd>The width of a bar in pixels. Also see &quot;bar_spacing&quot;. Use &quot;bar_width&quot; If you want to have fixed-width bars, no matter how wide the chart gets. Default: as wide as possible, within the constraints of the chart size and &quot;bar_spacing&quot; setting.</dd> 
<dt>bar_spacing</dt> 
<dd>Number of pixels to leave open between bars. This works well in most cases, but on some platforms, a value of 1 will be rounded off to 0. Use &quot;bar_spacing&quot; to get a fixed amount of space between bars, with variable bar widths, depending on the width of the chart. Note that if &quot;bar_width&quot; is also set, this setting will be ignored, and automatically calculated. Default: 0</dd> 
<dt>bargroup_spacing</dt> 
<dd>Number of pixels (in addition to whatever is specified in &quot;bar_spacing&quot;) to leave between groups of bars when multiple datasets are being displayed. Unlike &quot;bar_spacing&quot;, however, this parameter will hold its value if &quot;bar_width&quot; is set.</dd>
</dl> <h3>Options for graphs with lines</h3>
<dl> 
<dt>line_types</dt> 
<dd>Which line types to use for <i>lines</i> and <i>linespoints</i> graphs. This should be a reference to an array of numbers:  <pre>    $graph-&gt;set( line_types =&gt; [3, 2, 4] );
    </pre> <p>Available line types are 1: solid, 2: dashed, 3: dotted, 4: dot-dashed.</p> <p>Default: [1] (always use solid)</p> </dd> 
<dt>line_type_scale</dt> 
<dd>Controls the length of the dashes in the line types. default: 6.</dd> 
<dt>line_width</dt> 
<dd>The width of the line used in <i>lines</i> and <i>linespoints</i> graphs, in pixels. Default: 1.</dd> 
<dt>skip_undef</dt> 
<dd>For all other axes graph types, the default behaviour is (by their nature) to not draw a point when the Y value is &quot;undef&quot;. For line charts the point gets skipped as well, but the line is drawn between the points n-1 to n+1 directly. If &quot;skip_undef&quot; has a true value, there will be a gap in the chart where a Y value is undefined. <p>Note that a line will not be drawn unless there are <i>at least two</i> consecutive data points exist that have a defined value. The following data set will only plot a very short line towards the end if &quot;skip_undef&quot; is set:</p>  <pre>  @data = (
    [ qw( Jan Feb Mar Apr May Jun Jul Aug Sep Oct ) ],
    [ 1, undef, 2, undef, 3, undef, 4, undef, 5, 6 ]
  );
    </pre> <p>This option is useful when you have a consecutive gap in your data, or with linespoints charts. If you have data where you have intermittent gaps, be careful when you use this. Default value: 0</p> </dd>
</dl> <h3>Options for graphs with points</h3>
<dl> 
<dt>markers</dt> 
<dd>This controls the order of markers in <i>points</i> and <i>linespoints</i> graphs. This should be a reference to an array of numbers:  <pre>    $graph-&gt;set( markers =&gt; [3, 5, 6] );
    </pre> <p>Available markers are: 1: filled square, 2: open square, 3: horizontal cross, 4: diagonal cross, 5: filled diamond, 6: open diamond, 7: filled circle, 8: open circle, 9: horizontal line, 10: vertical line. Note that the last two are not part of the default list.</p> <p>Default: [1,2,3,4,5,6,7,8]</p> </dd> 
<dt>marker_size</dt> 
<dd>The size of the markers used in <i>points</i> and <i>linespoints</i> graphs, in pixels. Default: 4.</dd>
</dl> <h3>Options for mixed graphs</h3>
<dl> 
<dt>types</dt> 
<dd>A reference to an array with graph types, in the same order as the data sets. Possible values are:  <pre>  $graph-&gt;set( types =&gt; [qw(lines bars points area linespoints)] );
  $graph-&gt;set( types =&gt; ['lines', undef, undef, 'bars'] );
    </pre> <p>values that are undefined or unknown will be set to &quot;default_type&quot;.</p> <p>Default: all set to &quot;default_type&quot;</p> </dd> 
<dt>default_type</dt> 
<dd>The type of graph to draw for data sets that either have no type set, or that have an unknown type set. <p>Default: lines</p> </dd>
</dl> <h3>Graph legends (axestype graphs only)</h3>
<p>At the moment legend support is minimal.</p>
<p><b>Methods</b></p>
<dl> 
<dt>$graph-&gt;set_legend(<i></i><i>@legend_keys</i><i></i>);</dt> 
<dd>Sets the keys for the legend. The elements of @legend_keys correspond to the data sets as provided to <i></i><b><i>plot()</i></b><i></i>. <p>If a key is <i>undef</i> or an empty string, the legend entry will be skipped.</p> </dd> 
<dt>$graph-&gt;set_legend_font(<i>font name</i>);</dt> 
<dd>Sets the font for the legend text (see &quot;FONTS&quot;). Default: GD::gdTinyFont.</dd>
</dl>
<p><b>Options</b></p>
<dl> 
<dt>legend_placement</dt> 
<dd>Where to put the legend. This should be a two letter key of the form: 'B[LCR]|R[TCB]'. The first letter indicates the placement (<i>B</i>ottom or <i>R</i>ight), and the second letter the alignment (<i>L</i>eft, <i>R</i>ight, <i>C</i>enter, <i>T</i>op, or <i>B</i>ottom). Default: 'BC' <p>If the legend is placed at the bottom, some calculations will be made to ensure that there is some 'intelligent' wrapping going on. if the legend is placed at the right, all entries will be placed below each other.</p> </dd> 
<dt>legend_spacing</dt> 
<dd>The number of pixels to place around a legend item, and between a legend 'marker' and the text. Default: 4</dd> 
<dt>legend_marker_width, legend_marker_height</dt> 
<dd>The width and height of a legend 'marker' in pixels. Defaults: 12, 8</dd> 
<dt>lg_cols</dt> 
<dd>If you, for some reason, need to force the legend at the bottom to have a specific number of columns, you can use this. Default: computed</dd>
</dl> <h3>Options for pie graphs</h3>
<dl> 
<dt>3d</dt> 
<dd>If set to a true value, the pie chart will be drawn with a 3d look. Default: 1.</dd> 
<dt>pie_height</dt> 
<dd>The thickness of the pie when <i>3d</i> is true. Default: 0.1 x height.</dd> 
<dt>start_angle</dt> 
<dd>The angle at which the first data slice will be displayed, with 0 degrees being &quot;6 o'clock&quot;. Default: 0.</dd> 
<dt>suppress_angle</dt> 
<dd>If a pie slice is smaller than this angle (in degrees), a label will not be drawn on it. Default: 0.</dd> 
<dt>label</dt> 
<dd>Print this label below the pie. Default: undef.</dd>
</dl> <h2>COLOURS</h2>
<p>All references to colours in the options for this module have been shortened to clr. The main reason for this was that I didn't want to support two spellings for the same word ('colour' and 'color')</p>
<p>Wherever a colour is required, a colour name should be used from the package GD::Graph::colour. &quot;perldoc GD::Graph::colour&quot; should give you the documentation for that module, containing all valid colour names. I will probably change this to read the systems rgb.txt file if it is available.</p> <h2>FONTS</h2>
<p>Depending on your version of GD, this accepts both GD builtin fonts or the name of a TrueType font file. In the case of a TrueType font, you must specify the font size. See GD::Text for more details and other things, since all font handling in GD::Graph is delegated to there.</p>
<p>Examples:</p>

<pre>    $graph-&gt;set_title_font('/fonts/arial.ttf', 18);
    $graph-&gt;set_legend_font(gdTinyFont);
    $graph-&gt;set_legend_font(
        ['verdana', 'arial', gdMediumBoldFont], 12)
</pre>
<p>(The above discussion is based on GD::Text 0.65. Older versions have more restrictive behaviour).</p> <h2>HOTSPOTS</h2>
<p><i>Note that this is an experimental feature, and its interface may, and</i> <i>likely will, change in the future. It currently does not work for area</i> <i>charts or pie charts.</i></p>
<p><i>A known problem with hotspots for GD::Graph::hbars is that the x and y</i> <i>coordinate come out transposed. This probably won't be fixed until the</i> <i>redesign of this section</i></p>
<p>GD::Graph keeps an internal set of coordinates for each data point and for certain features of a chart, like the title and axis labels. This specification is very similar to the HTML image map specification, and in fact exists mainly for that purpose. You can get at these hotspots with the &quot;get_hotspot&quot; method for data point, and &quot;get_feature_coordinates&quot; for the chart features.</p>
<p>The &lt;get_hotspot&gt; method accepts two optional arguments, the number of the dataset you're interested in, and the number of the point in that dataset you're interested in. When called with two arguments, the method returns a list of one of the following forms:</p>

<pre>  'rect', x1, y1, x2, y2
  'poly', x1, y1, x2, y2, x3, y3, ....
  'line', xs, ys, xe, ye, width
</pre>
<p>The parameters for &quot;rect&quot; are the coordinates of the corners of the rectangle, the parameters for &quot;poly&quot; are the coordinates of the vertices of the polygon, and the parameters for the &quot;line&quot; are the coordinates for the start and end point, and the line width. It should be possible to almost directly translate these lists into HTML image map specifications.</p>
<p>If the second argument to &quot;get_hotspot&quot; is omitted, a list of references to arrays will be returned. This list represents all the points in the dataset specified, and each array referred to is of the form outlined above.</p>

<pre>  ['rect', x1, y1, x2, y2 ], ['rect', x1, y1, x2, y2], ...
</pre>
<p>if both arguments to &quot;get_hotspot&quot; are omitted, the list that comes back will contain references to arrays for each data set, which in turn contain references to arrays for each point.</p>

<pre>  [
    ['rect', x1, y1, x2, y2 ], ['rect', x1, y1, x2, y2], ...
  ],
  [
    ['line', xs, ys, xe, ye, w], ['line', xs, ys, xe, ye, w], ...
  ],...
</pre>
<p>The &quot;get_feature&quot; method, when called with the name of a feature, returns a single array reference with a type and coordinates as described above. When called with no arguments, a hash reference is returned with the keys being all the currently defined and set features, and the values array references with the type and coordinates for each of those features.</p> <h2>ERROR HANDLING</h2>
<p>GD::Graph objects inherit from the GD::Graph::Error class (not the other way around), so they behave in the same manner. The main feature of that behaviour is that you have the <b>error()</b> method available to get some information about what went wrong. The GD::Graph methods all return undef if something went wrong, so you should be able to write safe programs like this:</p>

<pre>  my $graph = GD::Graph-&gt;new()    or die GD::Graph-&gt;error;
  $graph-&gt;set( %attributes )      or die $graph-&gt;error;
  $graph-&gt;plot($gdg_data)         or die $graph-&gt;error;
</pre>
<p>More advanced usage is possible, and there are some caveats with this error handling, which are all explained in GD::Graph::Error.</p>
<p>Unfortunately, it is almost impossible to gracefully recover from an error in GD::Graph, so you really should get rid of the object, and recreate it from scratch if you want to recover. For example, to adjust the correct_width attribute if you get the error &quot;Horizontal size too small&quot; or &quot;Vertical size too small&quot; (in the case of hbar), you could do something like:</p>

<pre>  sub plot_graph
  {
      my $data    = shift;
      my %attribs = @_;
      my $graph   = GD::Graph::bars-&gt;new()
         or die GD::Graph-&gt;error;
      $graph-&gt;set(%attribs)     or die $graph-&gt;error;
      $graph-&gt;plot($data)       or die $graph-&gt;error;
  }
  
  my $gd;
  eval { $gd = plot_graph(\@data, %attribs) };
  if ($@)
  {
      die $@ unless $@ =~ /size too small/;
      $gd = plot_graph(\@data, %attribs, correct_width =&gt; 0);
  }
</pre>
<p>Of course, you could also adjust the width this way, and you can check for other errors.</p> <h2>NOTES</h2>
<p>As with all Modules for Perl: Please stick to using the interface. If you try to fiddle too much with knowledge of the internals of this module, you could get burned. I may change them at any time.</p> <h2>BUGS</h2>
<p>GD::Graph objects cannot be reused. To create a new plot, you have to create a new GD::Graph object.</p>
<p>Rotated charts (ones with the X axis on the left) can currently only be created for bars. With a little work, this will work for all others as well. Please, be patient :)</p>
<p>Other outstanding bugs can (alas) probably be found in the RT queue for this distribution, at http://rt.cpan.org/Public/Dist/Display.html?Name=GDGraph</p>
<p>If you think you have found a bug, please check first to see if it has already been reported. If it has not, please do (you can use the web interface above or send e-mail to &lt;bug-GDGraph@rt.cpan.org&gt;). Bug reports should contain as many as possible of the following:</p>
<ul> <li>a concise description of the buggy behavior and how it differs from what you expected,</li> <li>the versions of Perl, GD::Graph and GD that you are using,</li> <li>a short demonstration script that shows the bug in action,</li> <li>a patch that fixes it. :-)</li>
</ul>
<p>Of all of these, the third is probably the single most important, since producing a test case generally makes the explanation much more concise and understandable, as well as making it much simpler to show that the bug has been fixed. As an incidental benefit, if the bug is in fact caused by some code outside of GD::Graph, it will become apparent while you are writing the test case, thereby saving time and confusion for all concerned.</p> <h2>AUTHOR</h2>
<p>Martien Verbruggen &lt;mgjv@tradingpost.com.au&gt; Benjamin Warfield &lt;bwarfield@cpan.org&gt; Ruslan Zakirov Best Practical Solutions &lt;modules@bestpractical.com&gt;</p> <h3>Copyright</h3>
<pre> GIFgraph: Copyright (c) 1995-1999 Martien Verbruggen.
 Chart::PNGgraph: Copyright (c) 1999 Steve Bonds.
 GD::Graph: Copyright (c) 1999 Martien Verbruggen.
</pre>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h3>Acknowledgements</h3>
<p>Thanks to Steve Bonds for releasing Chart::PNGgraph, and keeping the code alive when GD reached version 1.20, and I didn't have time to do something about it.</p>
<p>Thanks to the following people for contributing code, or sending me fixes: Dave Belcher, Steve Bonds, Mike Bremford, Damon Brodie, Gary Deschaines, brian d foy, Edwin Hildebrand, Ari Jolma, Tim Meadowcroft, Honza Pazdziora, Scott Prahl, Ben Tilly, Vegard Vesterheim, Jeremy Wadsack.</p>
<p>And some people whose real name I don't know, and whose email address I'd rather not publicise without their consent.</p> <h2>SEE ALSO</h2>
<p>GD::Graph::FAQ, GD::Graph::Data, GD::Graph::Error, GD::Graph::colour</p>
