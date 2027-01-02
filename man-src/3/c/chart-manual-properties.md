---
title: "Chart::Manual::Properties(3)"
name: "chart-manual-properties"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-manual-properties/"
description: "Chart::Manual::Properties – complete guide to Chart's changeable properties"
---

<p>Chart::Manual::Properties – complete guide to Chart's changeable properties</p> <h2>INTRO</h2>
<p>Individual properties of a chart can be changed via method &quot;set&quot;:</p>

<pre>    $chart_object-&gt;set( %properties);
    $chart_object-&gt;set( key =&gt; 'value', ... );
</pre>
<p>This page documents all viable keys and values for this calls.</p>
<p>The first section lists the most common data types and their acceptable values.</p>
<p>Please note that all chart type reacts only to a distinct subset of properties. The section section therefore groups all properties by chart type or set of types, where they have an effect. The descriptions in this section are shortened to achive a tabular overview.</p>
<p>A fuller description of each property provides the third section, where they are alpabetically sorted.</p>
<p>The general layout of a chart image:</p> <h2>DATA TYPES</h2>
<p>Every key expects values of a certain data type. The more often occurring types are sorted, enumerated and decibed in this section.</p> <h3>boolean</h3>
<p>Yes or no decisions you can answer with the perlish 0 or 1 as well as with 'true' or 'false', which might be shortened to 't' and 'T' or 'f' and 'F'. 'none' as an alias of 'false' is also an option.</p> <h3>code</h3>
<p>Anonymous subroutine that usually takes the first argument and returns a transformed result:</p>

<pre>    sub { $_[0] + 1 }
</pre> <h3>color</h3>
<p>The usual options are:</p>

<pre>  names:  'blue'
</pre>
<p>All names are tabulated visually and by name under &quot;NAMES&quot; in Chart::Property::DataType::Color::Constant. You can also define a color with integer values in the RGB or HSL space. Acceptable ranges are for RGB: 3x 0..255 and for HSL: 0..359, 2 x 0..100.</p>

<pre>  RGB triplets: [0,255,255]
  RGB hashes: { Red =&gt;   0,  Green =&gt; 255, Blue =&gt; 255 }
  RGB hashes: { R   =&gt;   0,  G     =&gt; 255, B    =&gt; 255 }
  HSL hashes: { H   =&gt; 240,  S     =&gt; 100, L     =&gt; 50 }
  HSL hashes: { hue =&gt; 240, saturation =&gt; 100, lightness =&gt; 50 }
</pre>
<p>Detailed explanation and even more options you find under Graphics::Toolkit::Color.</p> <h3>font</h3>
<p>There are a handful GD built in font object, than can be referenced:</p>

<pre>    GD::Font-&gt;Tiny
    GD::Font-&gt;Small
    GD::Font-&gt;MediumBold 
    GD::Font-&gt;Large
    GD::Font-&gt;Giant
</pre> <h3>integer</h3>
<p>Whole numbers (without decimals) to set position, size and alike.</p> <h3>positive integer</h3>
<p>Integers greater or equal zero.</p> <h3>string</h3>
<p>Short texts for title, sub_title and labels on axis, tics and legend. Line breaks (&quot;/n&quot;) are only acceptable inside single quotes and in the &quot;title&quot;.</p> <h2>BY CHART TYPE</h2>
<p>Summary of all properties, grouped by chart type where there applicable. Sections are named after the Chart type in question, except <b>All</b> and <b>NoPie</b>. The format is: name ... type, description; &quot;default value&quot;.</p>
<p>Click on name for a longer explanation.</p> <h3>All</h3>
<p>Properties available in all chart types:</p>
<p>colors-background ... &quot;color&quot; of whole image background ; 'white'</p>
<p>colors-datasetx ..... &quot;color&quot; of points/lines/bars of dataset number x = 0..64</p>
<p>colors-grid_lines ... &quot;color&quot; of vertical and horizontal grid lines in the plot background; 'black'</p>
<p>colors-x_grid_lines . &quot;color&quot; of vertical grid lines; 'black'</p>
<p>colors-y_grid_lines . &quot;color&quot; of horizontal grid lines; 'black'</p>
<p>colors-text ......... &quot;color&quot; of all text ; 'black'</p>
<p>colors-title ........ &quot;color&quot; of text above the graph ; 'black'</p>
<p>colors-x_label ...... &quot;color&quot; of x-axis label text; 'black'</p>
<p>colors-y_label ...... &quot;color&quot; of y-axis (left side) label text; 'black'</p>
<p>colors-y_label2 .... &quot;color&quot; of y-axis (right side) label text; 'black'</p>
<p>colors-misc ....... &quot;color&quot; of boxes, ticks, axis and alike; 'black'</p>
<p>&quot;f_x_tick&quot; ................ &quot;code&quot; that transforms &quot;would have&quot; into actual tick label on left x-axis; &quot;undef&quot;</p>
<p>&quot;f_y_tick&quot; ............... &quot;code&quot; that transforms &quot;would have&quot; into actual tick label on right y-axis; &quot;undef&quot;</p>
<p>&quot;graph_border&quot; .......... space between graph and title + legend in pixel; 10</p>
<p>&quot;grey_background&quot; ...... bool: sets plot background to grey; 'true'</p>
<p>&quot;imagemap&quot; ............ bool: enable <b>imagemap_dump()</b>; 'false'</p>
<p>&quot;label_font&quot; .......... &quot;font&quot; of axis labels; GD::Font-&gt;MediumBold</p>
<p>&quot;legend&quot; .............. qw[left right top bottom none]: placement of the legend; 'right'</p>
<p>&quot;legend_font&quot; ......... &quot;font&quot; of the text in the legend; GD::Font-&gt;Small.</p>
<p>&quot;legend_labels&quot; ....... (array ref): labels of colors in legend; &quot;undef&quot;</p>
<p>&quot;png_border&quot; .......... pos_int: space between graph parts and image edge in pixel; 10</p>
<p>&quot;sub_title&quot; ........... &quot;string&quot;: text below the &quot;title&quot; in smaller letters; ''</p>
<p>&quot;text_space&quot; .......... pos_int: extra space around any text; 2</p>
<p>&quot;title&quot; ............... &quot;string&quot;: text on top of a chart; ''</p>
<p>&quot;title_font&quot; .......... &quot;font&quot; of the title text; GD::Font-&gt;Large</p>
<p>&quot;transparent&quot; ......... bool: full image background transparency; 'false'</p>
<p>&quot;x_label&quot; ............. &quot;string&quot;: x-axis label text; ''</p>
<p>&quot;y_label&quot; ............. &quot;string&quot;:label on the standard, left y-axis; ''</p>
<p>&quot;y_label2&quot; ............ &quot;string&quot;:label on right y-axis, if different; ''</p> <h3>NoPie</h3>
<p>Properties available in all chart types of kinda xy-plot, not &quot;Pie&quot;:</p>
<p>&quot;custom_x_ticks&quot; ..... (array ref): [0,3,4] displays 0th, 3rd, and 4th x-tick; &quot;undef&quot;</p>
<p>&quot;grid_lines&quot; ......... bool: draw vertical and horizontal grid lines; 'false'</p>
<p>&quot;include_zero&quot; ....... bool: forces y-axis to include zero; 'false'</p>
<p>&quot;integer_ticks_only&quot; . bool: draw x-axis ticks with label only on whole values; 'false'</p>
<p>&quot;max_val&quot; ............ pos_int: maximum value on y-axis; &quot;undef&quot;</p>
<p>&quot;max_x_ticks&quot; ........ pos_int: maximum of ticks and labels to draw on x-axis; 100</p>
<p>&quot;max_y_ticks&quot; ........ pos_int: maximum of ticks and labels to draw on y-axis; 100</p>
<p>&quot;min_val&quot; ............ pos_int: maximum value on y-axis; &quot;undef&quot;</p>
<p>&quot;min_x_ticks&quot; ........ pos_int: minimum of ticks and labels to draw on x-axis; 6 (min 2)</p>
<p>&quot;min_y_ticks&quot; ........ pos_int: minimum of ticks and labels to draw on y-axis; 6 (min 2)</p>
<p>&quot;precision&quot; .......... pos_int: nr. of numerals after the decimal point in axis labels; 3</p>
<p>&quot;skip_int_ticks&quot; ..... pos_int: draw only n'th tick on whole x-value; 1 (if &quot;integer_ticks_only&quot;)</p>
<p>&quot;skip_x_ticks&quot; ....... pos_int: draw only every n'th tick with label; 1</p>
<p>&quot;sort&quot; ............... bool: sort data in ascending order; 'false'</p>
<p>&quot;tick_label_font&quot; .... &quot;font&quot; of tick labels; GD::Font-&gt;Small</p>
<p>&quot;tick_len&quot; ........... pos_int: length of the x- and y-ticks in pixels; 4</p>
<p>&quot;x_grid_lines&quot; ....... bool: vertical grid lines matching x ticks; 'false'</p>
<p>&quot;x_ticks&quot; ............ qw[normal staggered vertical]: style of x-axis labels; 'normal'</p>
<p>&quot;xy_plot&quot; ............ bool: forces x-y-graph, with numeric x-axis; 'false'</p>
<p>&quot;y_axes&quot; ............. ('left', 'right', 'both'): position of y-axis;'left'</p>
<p>&quot;y_grid_lines&quot; ....... bool: horizontal grid lines matching y ticks; 'false'</p> <h3>Bars</h3>
<p>This includes Bars StackedBars and HorizontalBars.</p>
<p>&quot;spaced_bars&quot; ........ bool: leave space between the groups of bars; 'true'</p> <h3>HorizontalBars</h3>
<p>&quot;skip_y_ticks&quot; ....... pos_int: draw every n'th tick with label on y-axis; 1</p> <h3>Composite</h3>
<p>&quot;brush_style1&quot; ....... brush style of points associated with left y-axis; &quot;undef&quot;</p>
<p>&quot;brush_style2&quot; ....... brush style of points associated with right y-axis; &quot;undef&quot;</p>
<p>&quot;composite_info&quot; ..... (array of arrays) which data sets produce which chart types; &quot;undef&quot;</p>
<p>&quot;f_y_tick1&quot; .......... &quot;code&quot; that transforms &quot;would have&quot; into actual label on left y-axis; &quot;undef&quot;</p>
<p>&quot;f_y_tick2&quot; .......... &quot;code&quot; that transforms &quot;would have&quot; into actual label on right y-axis; &quot;undef&quot;</p>
<p>&quot;legend_example_size&quot; Length of the color example line in legend in pixel; 20</p>
<p>&quot;max_val1&quot; ........... &quot;code&quot; maximum y value on the left axis; &quot;undef&quot;</p>
<p>&quot;max_val2&quot; ........... &quot;code&quot; maximum y value on the right axis; &quot;undef&quot;</p>
<p>&quot;min_val1&quot; ........... &quot;code&quot; minimum y value on the left axis; &quot;undef&quot;</p>
<p>&quot;min_val2&quot; ........... &quot;code&quot; minimum y value on the right axis; &quot;undef&quot;</p>
<p>&quot;same_y_axes&quot; ........ &quot;code&quot; both y-axis have same min and max; &quot;undef&quot;</p>
<p>&quot;y_ticks1&quot; ........... pos_int: number of y ticks on left y-axis; &quot;undef&quot;</p>
<p>&quot;y_ticks2&quot; ........... pos_int: number of y ticks on right y-axis; &quot;undef&quot;</p> <h3>Direction</h3>
<p>&quot;angle_interval&quot; ..... pos_int: angle between radial lines; 30</p>
<p>&quot;arrow&quot; .............. bool: paint points as arrows; 'false'</p>
<p>&quot;brush_size&quot; ......... pos_int: width of the lines in pixels; 6</p>
<p>&quot;line&quot; ............... bool: connected points with lines; 'false'</p>
<p>&quot;max_circles&quot; ........ pos_int: max nr. of coordinate grid circles; 100</p>
<p>&quot;min_circles&quot; ........ pos_int: min nr. of coordinate grid circles; 4 (min. 2)</p>
<p>&quot;pair&quot; ............... bool: use odd numbered data sets to build pairs with the next; 'false'</p>
<p>&quot;point&quot; .............. bool: paint points at all (or only lines); 'false'</p>
<p>&quot;polar&quot; .............. bool: reverse x axis; 'false'</p>
<p>&quot;pt_size&quot; ............ pos_int: radius of points in pixels; 18</p> <h3>ErrorBars</h3>
<p>&quot;brush_size&quot; ......... pos_int: width of the lines in pixels; 6</p>
<p>&quot;pt_size&quot; ............ pos_int: radius of points in pixels; 18</p>
<p>&quot;same_error&quot; ......... bool: same values for upper and lower error bounds; 'false'</p> <h3>Lines</h3>
<p>including chart type LinesPoints</p>
<p>&quot;brush_size&quot; ......... pos_int: width of the lines in pixels; 6</p> <h3>Points</h3>
<p>including chart type LinesPoints</p>
<p>&quot;brushStyle&quot; ......... shape of the points; 'FilledCircle'</p>
<p>&quot;pt_size&quot; ............ pos_int: radius of points in pixels; 18</p> <h3>Pie</h3>
<p>&quot;label_values&quot; ....... qw[percent value both none]: label content on pie slice label; 'percent'</p>
<p>&quot;legend_label_values&quot; qw[percent value both none]: label content in the legend; 'value'</p>
<p>&quot;legend_lines&quot; ....... bool: draw lines connecting pie slices and label; 'false'</p>
<p>&quot;ring&quot; ............... &quot;real&quot;: percentage of visible radius; 1 (full pie)</p> <h3>Split</h3>
<p>&quot;interval&quot; ........... pos_int: interval of a plot segment; 'undef'</p>
<p>&quot;interval_ticks&quot; ..... pos_int: number of ticks on x-axis; 5</p>
<p>&quot;scale&quot; .............. &quot;integer&quot;: factor for y-values; 1</p>
<p>&quot;start&quot; .............. &quot;integer&quot;: start value of the first interval; 'undef'</p> <h2>ALPHABETICALLY</h2> <h3>angle_interval</h3>
<p>&quot;Direction&quot; only: how many radial lines should be drawn. The default value is 30, which means that a line will be drawn every 30 degrees. Valid Values are: 0, 5, 10, 15, 20, 30, 45 and 60. If you choose 0, direction will draw no line.</p> <h3>arrow</h3>
<p>&quot;Direction&quot; only: Bool that if 'true', chart will draw a arrow from the center to the point. Defaults to 'false'.</p> <h3>brush_size</h3>
<p>&quot;Lines&quot; only: Integer sets the width of the lines in pixels. Default is 6.</p> <h3>background</h3>
<p>see &quot;colors&quot;</p> <h3>brushStyle</h3>
<p>Sets the shape of points for Chart::Points, Chart::LinesPoints.</p>
<p>Possible values are: 'FilledCircle', 'circle', 'donut', 'OpenCircle', 'fatPlus', 'triangle', 'upsidedownTriangle', 'square', 'hollowSquare', 'OpenRectangle', 'FilledDiamond', 'OpenDiamond', 'Star', 'OpenStar'. Default: 'FilledCircle'. Look at Demo at &quot;Points&quot; in Chart::Manual::Types.</p> <h3>brush_style1</h3>
<p>&quot;Composite&quot; only: brush style of points associated with left y-axis.</p> <h3>brush_style2</h3>
<p>&quot;Composite&quot; only: brush style of points associated with right y-axis.</p> <h3>colors</h3>
<p>The key &quot;colors&quot; is special, because there are a lot of things that need to be colored. That's why its value is a hash with keys within, which name what exactly needs to be colored. Their value has to be a color definition (name, RGB array ref or HSL hash ref):</p>

<pre>    $obj-&gt;set('colors' =&gt; {'background' =&gt; [255,255,255]});
</pre>
<p>sets the background color to white (which is the default). Valid keys are:</p>

<pre>    'background' (background color for the image)
    'title' (color of the title)
    'text' (all the text in the chart)
    'x_label' (color of the x-axis label)
    'y_label' (color of the first y axis label)
    'y_label2' (color of the second y axis label)
    'grid_lines' (color of the grid lines)
    'x_grid_lines' (color of the x grid lines - for x axis ticks)
    'y_grid_lines' (color of the y grid lines - for to left y axis ticks)
    'y2_grid_lines' (color of the y2 grid lines - for right y axis ticks)
    'dataset0'..'dataset63' (the different datasets)
    'misc' (everything else, ie. axis, ticks, box around the legend)
</pre>
<p>NB. For composite charts, there is a limit of 8 datasets per component. The colors for 'dataset8' through 'dataset15' become the colors for 'dataset0' through 'dataset7' for the second component chart.</p> <h3>composite_info</h3>
<p>&quot;Composite&quot; only: information about which data set gets visualized by which chart type. It should be a reference to an array of array references, containing information like the following:</p>

<pre>    $obj-&gt;set ('composite_info' =&gt; [ ['Bars', [1,2]],
                     ['Lines', [3,4] ] ]);
</pre>
<p>This example would set the two component charts to be a bar chart and a line chart. It would use the first two data sets for the bar chart (note that the numbering starts at 1, not zero like most of the other numbered things in Chart), and the second two data sets for the line chart. The default is undef.</p>
<p>NB. Chart::Composite can only do two component charts.</p> <h3>custom_x_ticks</h3>
<p>Used in &quot;Points&quot;, &quot;Lines&quot;, &quot;Linespoints&quot;, &quot;Errorbars&quot;, and &quot;Bars&quot; charts. This option allows you to you to specify exactly which x-ticks and x-tick labels should be drawn. It should be assigned a reference to an array of desired ticks. Just remember that I'm counting from the 0th element of the array. (ie., if 'custom_x_ticks' is assigned [0,3,4], then the 0th, 3rd, and 4th x-ticks will be displayed)</p> <h3>datasetx</h3>
<p>see &quot;colors&quot;</p> <h3>f_x_tick</h3>
<p>Needs a reference to a function (&quot;code&quot;) which uses the x-tick labels generated by the '@data[0]' as the argument. The result of this function can reformat the labels. For instance</p>

<pre>   $obj -&gt; set ('f_x_tick' =&gt; \&amp;formatter );
</pre>
<p>An example for the function formatter: x labels are seconds since an event. The referenced function can transform this seconds to hour, minutes and seconds.</p> <h3>f_y_tick</h3>
<p>The same situation as for 'f_x_tick' but now used for y labels.</p> <h3>f_y_tick1</h3>
<p>&quot;Composite&quot; only: &quot;code&quot; ref to a function which has one argument and has to return a string which labels the first resp. second y axis. Both default to undef.</p> <h3>f_y_tick2</h3>
<p>&quot;Composite&quot; only: &quot;code&quot; ref to a function which has one argument and has to return a string which labels the first resp. second y axis. Both default to undef.</p> <h3>graph_border</h3>
<p>&quot;Pie&quot; only: Sets the number of pixels used as a border between the title/labels and the actual graph within the image. Defaults to 10.</p> <h3>grey_background</h3>
<p>Puts a nice soft grey background on the data plot area when set to 'true'. Default is 'true'.</p> <h3>grid_lines</h3>
<p>bool: draw grid lines matching up to x and y ticks. Default is 'false'.</p> <h3>imagemap</h3>
<p>Lets Chart know you're going to ask for information about the placement of the data for use in creating an image map from the png. This information can be retrieved using the <b>imagemap_dump()</b> method. NB. that the <b>imagemap_dump()</b> method cannot be called until after the Chart has been generated.</p> <h3>include_zero</h3>
<p>If 'true', forces the y-axis to include zero if it is not in the dataset range. Default is 'false'.</p>
<p>In general, it is better to use this, than to set the &quot;min_val&quot; if that is all you want to achieve.</p> <h3>integer_ticks_only</h3>
<p>bool specifies to draw the x- and y-ticks at floating point values (as normal) or when set to 'true' only at integer values. Default: 'false'</p> <h3>interval</h3>
<p>&quot;Split&quot; only: Sets the interval of one partition of plot. Defaults 'undef'.</p> <h3>interval_ticks</h3>
<p>&quot;Split&quot; only: Number of ticks for the x-axis. Defaults to 5.</p> <h3>label_font</h3>
<p>This option changes the &quot;font&quot; of the axis labels. Default is GD::Font-&gt;MediumBold.</p> <h3>label_values</h3>
<p>&quot;Pie&quot; only: What kind of value labels to show alongside the pie. Valid values are 'percent', 'value', 'both' and 'none'. Defaults to 'percent'.</p> <h3>legend</h3>
<p>Specifies the placement of the legend. Valid values are 'left', 'right', 'top', 'bottom'. Setting this to 'none' tells chart not to draw a legend. Default is 'right'.</p> <h3>legend_example_size</h3>
<p>&quot;Composite&quot; only: Length of the example line in the legend in pixels. Defaults to 20.</p> <h3>legend_font</h3>
<p>This option changes the &quot;font&quot; of the text in the legend. Default is GD::Font-&gt;Small.</p> <h3>legend_labels</h3>
<p>Array reference containing texts, which are the labels assigned to each color in the legend. Amount has to correspond to the amount of data sets.</p>

<pre>  @labels = ('foo', 'bar');
  $obj-&gt;set ('legend_labels' =&gt; \@labels);
</pre>
<p>Default is empty, in which case 'Dataset 1', 'Dataset 2', etc. are used as the labels.</p> <h3>legend_label_values</h3>
<p>&quot;Pie&quot; only: What labels to draw in the legend. Valid values are c&lt;'percent'&gt;, 'value', 'both' and 'none'. Defaults to 'value'.</p> <h3>legend_lines</h3>
<p>&quot;Pie&quot; only: bool to decide if lines connecting pie slices and label are drawn. Default is 'false'.</p> <h3>label_values</h3>
<p>&quot;Pie&quot; only: Labels to draw beside the pie slices. Valid values are 'percent', 'value', 'both' and 'none'. Defaults to 'percent'.</p> <h3>line</h3>
<p>&quot;Direction&quot; only: If you turn this option to 'true', then point will be connected with lines. Defaults to 'false'.</p> <h3>max_circles</h3>
<p>&quot;Direction&quot; only: Sets the maximum number of circles in the coordinate system. Default is 100. This limit is used to avoid plotting an unreasonable large number of ticks if non-round values are used for the min_val and max_val.</p> <h3>max_val</h3>
<p>Sets the maximum y-value on the graph, overriding the normal auto-scaling. Default is undef.</p> <h3>max_val1</h3>
<p>&quot;Composite&quot; only: Maximum y-value for the first (left y-axis) components. Default to undef.</p> <h3>max_val2</h3>
<p>&quot;Composite&quot; only: Maximum y-value for the second (right y-axis) components. Default to undef.</p> <h3>max_x_ticks</h3>
<p>Work similar as 'max_y_ticks' and 'min_y_ticks'. Of course, only for a xy_plot.</p> <h3>max_y_ticks</h3>
<p>Sets the maximum number of y_ticks to draw when generating a scale. Default is 100. This limit is used to avoid plotting an unreasonable large number of ticks if non-round values are used for the min_val and max_val.</p>
<p>The value for 'max_y_ticks' should be at least 5 times larger than 'min_y_ticks'.</p> <h3>min_circles</h3>
<p>&quot;Direction&quot; only: Sets the minimum number of circles when generating a scale for direction. Default is 4, minimum is 2.</p> <h3>min_val</h3>
<p>Sets the minimum y-value on the graph, overriding the normal auto-scaling. Default is undef.</p>
<p>Caution: should be used when setting 'max_val' and 'min_val' to floating point or non-round numbers. This is because the scale must start &amp; end on a tick, ticks must have round-number intervals, and include round numbers.</p>
<p>Example: Suppose your data set has a range of 35-114 units. If you specify them as the 'min_val' &amp; 'max_val', the y_axis will be plotted with 80 ticks every 1 unit.. If no 'min_val' &amp; 'max_val', the system will auto scale the range to 30-120 with 10 ticks every 10 units.</p>
<p>If the 'min_val' &amp; 'max_val' are specified to excessive precision, they may be overridden by the system, plotting a maximum 'max_y_ticks' ticks.</p> <h3>min_val1</h3>
<p>&quot;Composite&quot; only: Minimum y-value for the first (left y-axis) component. Default to undef.</p> <h3>min_val2</h3>
<p>&quot;Composite&quot; only: Minimum y-value for the second (right y-axis) component. Default to undef.</p> <h3>min_x_ticks</h3>
<p>Work similar as 'max_y_ticks' and 'min_y_ticks'. Of course, only for a xy_plot.</p> <h3>min_y_ticks</h3>
<p>Sets the minimum number of y_ticks to draw when generating a scale. Default is 6, The minimum is 2.</p> <h3>no_cache</h3>
<p>Adds Pragma: no-cache to the http header while output for CGI. Be careful with this one, as Netscape 4.5 is unfriendly with POST using this method.</p> <h3>pairs</h3>
<p>Direction only: bool if 'true', Chart uses the first dataset as a set of degrees and the second dataset as a set of values. Then, the third set is a set of degrees and the fourth a set of values ... If 'pairs' is set to 'false', Chart uses the first dataset as a set of angels and all following datasets as sets of values. Defaults to 'false'.</p> <h3>png_border</h3>
<p>Sets the number of pixels used as a border between the graph and the edges of the image. Defaults to 10.</p> <h3>point</h3>
<p>Indicates to draw points in a direction chart. 'true' or 'false' possible. Defaults to 'true'.</p> <h3>polar</h3>
<p>&quot;Direction&quot; only: If set 'true', the maximum x value is in the center of the coordinate system. Defaults to 'false'.</p> <h3>precision</h3>
<p>Sets the number of numerals after the decimal point. Affects in most cases the y-axis. But also the x-axis if &quot;xy_plot&quot; was set and also the labels in a pie chart. Defaults to 3.</p> <h3>pt_size</h3>
<p>&quot;Points&quot; and &quot;LinesPoints&quot; only: Sets the radius of the points in pixels. Default is 18.</p> <h3>ring</h3>
<p>&quot;Pie&quot; only: sets the &quot;thickness&quot; of the pie, the percentage of the radius, which is visible. Defaults to 1 (full pie chart). Good values are between 0.2 and 0.4.</p> <h3>scale</h3>
<p>&quot;Split&quot; only: Every y-value will be multiplied with that value, but the scale won't change. Which means that split allows one to overdraw certain rows! Only useful if you want to give prominence to the maximal amplitudes of the data. Defaults to 1.</p> <h3>same_error</h3>
<p>&quot;ErrorBars&quot; only: It tells chart that you want use the same error value of a data point if set to 'true'. Look at the documentation to see how the module ErrorBars works. Default: 'false'.</p> <h3>same_y_axes</h3>
<p>&quot;Composite&quot; only: Forces both component charts to use the same maximum and minimum y-values if set to 'true'. This helps to keep the composite charts from being too confusing. Default is &quot;undef&quot;.</p> <h3>skip_int_ticks</h3>
<p>If 'true' the labels and ticks will be drawn every nth tick. Of course in horizontalBars it affects the x-axis. Default to 1, no skipping.</p> <h3>skip_x_ticks</h3>
<p>Sets the number of x-ticks and x-tick labels to skip. (ie. if 'skip_x_ticks' was set to 4, Chart would draw every 4th x-tick and x-tick label). Default is &quot;undef&quot;.</p> <h3>skip_y_ticks</h3>
<p>&quot;HorizontalBars&quot; only: Draw only every n'th tick with label on y-axis. does for other charts. Defaults to 1 (draw all).</p> <h3>sort</h3>
<p>In a xy-plot, the data will be sorted ascending if set to 'true'. (Should be set if the data isn't sorted, especially in Lines, Split and LinesPoints) In a Pareto Chart the data will be sorted descending. Defaults to 'false'.</p> <h3>spaced_bars</h3>
<p>&quot;Bars&quot; only: Leaves space between the groups of bars at each data point when set to 'true'. This just makes it easier to read a bar chart. Default is 'true'.</p> <h3>start</h3>
<p>&quot;Split&quot; only: Sets the start value of the first interval. If the x coordinate of the first data point is zero, you should 'set' to zero. Default is 'undef'.</p> <h3>sub_title</h3>
<p>Write a sub-title under the &quot;title&quot; in smaller letters. Default is empty.</p> <h3>text_space</h3>
<p>Sets the amount of space left on the sides (lext and right) of text, (title, legend, label) to make it more readable. Defaults to 2.</p> <h3>tick_label_font</h3>
<p>This is the font for the tick labels. It also needs a GD font object as an argument. Default is GD::Font-&gt;Small.</p> <h3>tick_len</h3>
<p>Sets the length of the x- and y-ticks in pixels. Default is 4.</p> <h3>title</h3>
<p>Content of title text. If empty, no title is drawn. It recognizes '\n' as a newline, and acts accordingly. Remember, if you want to use normal quotation marks instead of single quotation marks then you have to quote &quot;\\n&quot;. Default is empty.</p> <h3>title_font</h3>
<p>This option changes the &quot;font&quot; of the title. Default is GD::Font-&gt;Large.</p> <h3>transparent</h3>
<p>Makes the background of the whole image transparent if set to 'true'. Useful for making web page images. Default is 'false'.</p> <h3>x_grid_lines</h3>
<p>Draws vertical grid lines matching up to x ticks if set to 'true'. Default is 'false'.</p> <h3>x_label</h3>
<p>Tells Chart what to use for the x-axis label. If empty, no label is drawn. Default is empty.</p> <h3>x_ticks</h3>
<p>Specifies how to draw the x-tick labels. Valid values are 1: 'normal', 2: 'staggered' (alternating on upper and lower row - for very long labels), and 3: 'vertical' (the labels are draw upwards in right angle). Default is 'normal'.</p> <h3>xy_plot</h3>
<p>Forces Chart to plot a x-y-graph, which means, that the x-axis is also numeric if set to 'true'. Very useful for mathematical graphs. Works for Lines, Points, LinesPoints and ErrorBars. Split makes always a xy_plot. Defaults to 'false'.</p> <h3>y_label</h3>
<p>Tells Chart what to use for labels on the standard, left y-axis. If empty, no label is drawn. Default is empty ('').</p> <h3>y_label2</h3>
<p>Text of the label on the second, right y-axis (if different from left). If empty, no label is drawn. Default is empty ('').</p> <h3>y_axes</h3>
<p>Tells Chart where to place the y-axis. Has no effect on Composite and Pie. Valid values are 'left', 'right' and 'both'. Defaults to 'left'.</p> <h3>y_grid_lines</h3>
<p>Draws horizontal grid lines matching up to y ticks if set to 'true'. Default is 'false'.</p> <h3>y_ticks1</h3>
<p>Composite only: number of y ticks to use on the first and second y-axis (y_ticks2). Please note that if you just set the 'y_ticks' option, both axes will use that number of y ticks. Both default to undef.</p> <h3>y_ticks2</h3>
<p>see &quot;y_ticks1&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2022 David Bonner, Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>David Bonner, Chart Group,</p>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p>
