---
title: "Chart::Clicker::Axis(3)"
name: "chart-clicker-axis"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-axis/"
description: "Chart::Clicker::Axis – An X or Y Axis"
---

<p>Chart::Clicker::Axis – An X or Y Axis</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker::Axis;
  use Graphics::Primitive::Font;
  use Graphics::Primitive::Brush;
  my $axis = Chart::Clicker::Axis-&gt;new({
    label_font  =&gt; Graphics::Primitive::Font-&gt;new,
    orientation =&gt; 'vertical',
    position =&gt; 'left',
    brush =&gt; Graphics::Primitive::Brush-&gt;new,
    visible =&gt; 1,
  });</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker::Axis represents the plot of the chart.</p> <h2>ATTRIBUTES</h2> <h3>height</h3>
<p>The height of the axis.</p> <h3>width</h3>
<p>This axis' width.</p> <h3>tick_label_angle</h3>
<p>The angle (in radians) to rotate the tick's labels.</p> <h3>tick_division_type</h3>
<p>Selects the algorithm for dividing the graph axis into labelled ticks.</p>
<p>The currently included algorithms are: &quot;Exact&quot; in Chart::Clicker::Data::DivisionType::Exact, &quot;LinearRounded&quot; in Chart::Clicker::Data::DivisionType::LinearRounded.</p>
<p>You may write your own by providing a Moose Role which includes Role Chart::Clicker::Data::DivisionType and prefixing the module name with + when setting tick_division_type.</p>

<pre> Chart::Clicker::Axis-&gt;new(tick_division_type =&gt; '+MyApp::TickDivision');
</pre>
<p>This value should only be set once per axis.</p> <h3>baseline</h3>
<p>The 'baseline' value of this axis. This is used by some renderers to change the way a value is marked. The Bar render, for instance, considers values below the base to be 'negative'.</p> <h3>brush</h3>
<p>The brush for this axis. Expects a Graphics::Primitve::Brush.</p> <h3>color</h3>
<p>The color of the axis' border. Expects a Graphics::Color::RGB object. Defaults to black.</p> <h3>format</h3>
<p>The format to use for the axis values.</p>
<p>If the format is a string then format is applied to each value 'tick' via sprintf. See sprintf perldoc for details! This is useful for situations where the values end up with repeating decimals.</p>
<p>If the format is a coderef then that coderef will be executed and the value passed to it as an argument.</p>

<pre>  my $nf = Number::Format-&gt;new;
  $default-&gt;domain_axis-&gt;format(sub { return $nf-&gt;format_number(shift); });
</pre> <h3>fudge_amount</h3>
<p>The amount to 'fudge' the span of this axis. You should supply a percentage (in decimal form) and the axis will grow at both ends by the supplied amount. This is useful when you want a bit of padding above and below the dataset.</p>
<p>As an example, a fugdge_amount of .10 on an axis with a span of 10 to 50 would add 5 to the top and bottom of the axis.</p> <h3>hidden</h3>
<p>This axis' hidden flag. If this is true then the Axis will not be drawn.</p> <h3>label</h3>
<p>The label of the axis.</p> <h3>label_color</h3>
<p>The color of the Axis' labels. Expects a Graphics::Color::RGB object.</p> <h3>label_font</h3>
<p>The font used for the axis' label. Expects a Graphics::Primitive::Font object.</p> <h3>layout_manager</h3>
<p>Set/Get the Layout Manager. Defaults to Layout::Manager::Absolute.</p> <h3>orientation</h3>
<p>The orientation of this axis. See Graphics::Primitive::Oriented.</p> <h3>position</h3>
<p>The position of the axis on the chart.</p> <h3>range</h3>
<p>The Range for this axis. Expects a Chart::Clicker::Data::Range object. You may use this to explicitly set an upper and lower bound for the chart:</p>

<pre>  $axis-&gt;range-&gt;max(1000);
  $axis-&gt;range-&gt;min(1);
</pre> <h3>show_ticks</h3>
<p>If this is value is false then 'ticks' and their labels will not drawn for this axis.</p> <h3>staggered</h3>
<p>If true, causes horizontally labeled axes to 'stagger' the labels so that half are at the top of the box and the other half are at the bottom. This makes long, overlapping labels less likely to overlap. It only does something useful with <b>horizontal</b> labels.</p> <h3>skip_range</h3>
<p>Allows you to specify a range of values that will be skipped completely on this axis. This is often used to trim a large, unremarkable section of data. If, for example, 50% of your values fall below 10 and 50% fall above 100 it is useless to bother charting the 10 to 100 range. Skipping it with this attribute will make for a much more useful chart, albeit somewhat visually skewed.</p>

<pre>  $axis-&gt;skip_range(Chart::Clicker::Data::Range-&gt;new(lower =&gt; 10, upper =&gt; 100));
</pre>
<p>Note that <b>any</b> data points, including ticks, that fall inside the range specified will be completely ignored.</p> <h3>tick_font</h3>
<p>The font used for the axis' ticks. Expects a Graphics::Primitive::Font object.</p> <h3>tick_label_color</h3>
<p>The color of the tick labels. Expects a Graphics::Color::RGB object.</p> <h3>tick_labels</h3>
<p>The arrayref of labels to show for ticks on this Axis. This arrayref is consulted for every tick, in order. So placing a string at the zeroeth index will result in it being displayed on the zeroeth tick, etc, etc.</p> <h3>tick_values</h3>
<p>The arrayref of values show as ticks on this Axis.</p> <h3>ticks</h3>
<p>The number of 'ticks' to show. Setting this will divide the range on this axis by the specified value to establish tick values. This will have no effect if you specify tick_values.</p> <h2>METHODS</h2> <h3>add_to_tick_values</h3>
<p>Add a value to the list of tick values.</p> <h3>clear_tick_values</h3>
<p>Clear all tick values.</p> <h3>tick_value_count</h3>
<p>Get a count of tick values.</p> <h3>mark</h3>
<p>Given a span and a value, returns it's pixel position on this Axis.</p> <h3>format_value</h3>
<p>Given a value, returns it formatted using this Axis' formatter.</p> <h3>divvy</h3>
<p>Retrieves the divisions or ticks for the axis.</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
