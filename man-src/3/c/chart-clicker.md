---
title: "Chart::Clicker(3)"
name: "chart-clicker"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker/"
description: "Chart::Clicker – Powerful, extensible charting."
---

<p>Chart::Clicker – Powerful, extensible charting.</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>SYNOPSIS</h2>
<pre><code>  use Chart::Clicker;
  my $cc = Chart::Clicker-&gt;new;
  my @values = (42, 25, 86, 23, 2, 19, 103, 12, 54, 9);
  $cc-&gt;add_data('Sales', \@values);
  # alternately, you can add data one bit at a time...
  foreach my $v (@values) {
    $cc-&gt;add_data('Sales', $v);
  }
  # Or, if you want to specify the keys you can use a hashref
  my $data = { 12 =&gt; 123, 13 =&gt; 341, 14 =&gt; 1241 };
  $cc-&gt;add_data('Sales', $data);
  $cc-&gt;write_output('foo.png');</code></pre><h2>DESCRIPTION</h2>
<p>Chart::Clicker aims to be a powerful, extensible charting package that creates really pretty output. Charts can be saved in png, svg, pdf and postscript format.</p>
<p>Clicker leverages the power of Graphics::Primitive to create snazzy graphics without being tied to specific backend. You may want to begin with Chart::Clicker::Tutorial.</p> <h2>EXAMPLES</h2>
<p>For code examples see the examples repository on GitHub: &lt;http://github.com/gphat/chart-clicker-examples/&gt;</p> <h2>FEATURES</h2> <h3>Renderers</h3>
<p>Clicker supports the following renderers:</p>
<dl> 
<dt><b>Line</b></dt> 
 
<dt><b>StackedLine</b></dt> 
 
<dt><b>Bar</b></dt> 
 
<dt><b>StackedBar</b></dt> 
 
<dt><b>Area</b></dt> 
 
<dt><b>StackedArea</b></dt> 
 
<dt><b>Bubble</b></dt> 
 
<dt><b>CandleStick</b></dt> 
 
<dt><b>Point</b></dt> 
 
<dt><b>Pie</b></dt> 
 
<dt><b>PolarArea</b></dt> 

</dl> <h2>ADDING DATA</h2>
<p>The synopsis shows the simple way to add data.</p>

<pre>  my @values = (42, 25, 86, 23, 2, 19, 103, 12, 54, 9);
  foreach my $v (@values) {
    $cc-&gt;add_data('Sales', $v);
  }
</pre>
<p>This is a convenience method provided to make simple cases much simpler. Adding multiple Series to a chart is as easy as changing the name argument of &quot;add_data&quot;. Each unique first argument will result in a separate series. See the docs for &quot;add_data&quot; to learn more.</p>
<p>If you'd like to use the more advanced features of Clicker you'll need to shake off this simple method and build Series &amp; DataSets explicitly.</p>

<pre>  use Chart::Clicker::Data::Series;
  use Chart::Clicker::Data::DataSet;
  ...
  my $series = Chart::Clicker::Data::Series-&gt;new(
    keys    =&gt; [ 1, 2, 3, 4, 5, 6, 7, 8, 9, 10 ],
    values  =&gt; [ 42, 25, 86, 23, 2, 19, 103, 12, 54, 9 ],
  );
  my $ds = Chart::Clicker::Data::DataSet-&gt;new(series =&gt; [ $series ]);
  $cc-&gt;add_to_datasets($ds);
</pre>
<p>This used to be the only way to add data, but repeated requests to make the common case easier resulted in the inclusion of &quot;add_data&quot;.</p> <h2>CONTEXTS</h2>
<p>The normal use case for a chart is a couple of datasets on the same axes. Sometimes you want to chart one or more datasets on different axes. A common need for this is when you are comparing two datasets of vastly different scale such as the number of employees in an office (1-10) to monthly revenues (10s of thousands). On a normal chart the number of employees would show up as a flat line at the bottom of the chart.</p>
<p>To correct this, Clicker has contexts. A context is a pair of axes, a renderer and a name. The name is the 'key' by which you will refer to the context.</p>

<pre>  my $context = Chart::Clicker::Context-&gt;new( name =&gt; 'sales' );
  $clicker-&gt;add_to_contexts($context);
  $dataset-&gt;context('sales');
  $clicker-&gt;add_to_datasets($dataset);
</pre>
<p>New contexts provide a fresh domain and range axis and default to a Line renderer.</p>
<p><b>Caveat</b>: Clicker expects that the default context (identified by the string &quot;default&quot;) will always be present. It is from this context that some of Clicker's internals draw their values. You should use the default context unless you need more than one, in which case you should use &quot;default&quot; as the base context.</p> <h2>FORMATS &amp; OUTPUT</h2>
<p>Clicker supports PNG, SVG, PDF and PostScript output. To change your output type, specificy it when you create your Clicker object:</p>

<pre>  my $cc = Chart::Clicker-&gt;new(format =&gt; 'pdf', ...);
  # ...
  $cc-&gt;write_output('chart.pdf');
</pre>
<p>If you are looking to get a scalar of the output for use with HTTP or similar things, you can use:</p>

<pre>  # ... make your chart
  $cc-&gt;draw;
  my $image_data = $cc-&gt;rendered_data;
</pre>
<p>If you happen to be using Catalyst then take a look at Catalyst::View::Graphics::Primitive.</p> <h2>ATTRIBUTES</h2> <h3>background_color</h3>
<p>Set/Get the background color. Defaults to white.</p> <h3>border</h3>
<p>Set/Get the border.</p> <h3>color_allocator</h3>
<p>Set/Get the color_allocator for this chart.</p> <h3>contexts</h3>
<p>Set/Get the contexts for this chart.</p> <h3>datasets</h3>
<p>Get/Set the datasets for this chart.</p> <h3>driver</h3>
<p>Set/Get the driver used to render this Chart. Defaults to Graphics::Primitive::Driver::Cairo.</p> <h3>format</h3>
<p>Get the format for this Chart. Required in the constructor. Must be on of Png, Pdf, Ps or Svg.</p> <h3>plot_mode</h3>
<p>Fast or slow plot mode. When in fast mode, data elements that are deemed to be superfluous or invisible will not be drawn. Default is 'slow'</p> <h3>grid_over</h3>
<p>Flag controlling if the grid is rendered <b>over</b> the data. Defaults to 0. You probably want to set the grid's background color to an alpha of 0 if you enable this flag.</p> <h3>height</h3>
<p>Set/Get the height. Defaults to 300.</p> <h3>layout_manager</h3>
<p>Set/Get the layout manager. Defaults to Layout::Manager::Compass.</p> <h3>legend</h3>
<p>Set/Get the legend that will be used with this chart.</p> <h3>legend_position</h3>
<p>The position the legend will be added. Should be one of north, south, east, west or center as required by Layout::Manager::Compass.</p> <h3>marker_overlay</h3>
<p>Set/Get the marker overlay object that will be used if this chart has markers. This is lazily constructed to save time.</p> <h3>over_decorations</h3>
<p>Set/Get an arrayref of &quot;over decorations&quot;, or things that are drawn OVER the chart. This is an advanced feature. See &quot;overaxis-bar.pl&quot; in the examples.</p> <h3>padding</h3>
<p>Set/Get the padding. Defaults to 3px on all sides.</p> <h3>plot</h3>
<p>Set/Get the plot on which things are drawn.</p> <h3>subgraphs</h3>
<p>You can add &quot;child&quot; graphs to this one via &quot;add_subgraph&quot;. These must be Chart::Clicker objects and they will be added to the bottom of the existing chart. This is a rather esoteric feature.</p> <h3>title</h3>
<p>Set/Get the title component for this chart. This is a Graphics::Primitive::TextBox, not a string. To set the title of a chart you should access the TextBox's &quot;text&quot; method.</p>

<pre>  $cc-&gt;title-&gt;text('A Title!');
  $cc-&gt;title-&gt;font-&gt;size(20);
  # etc, etc
</pre>
<p>If the title has text then it is added to the chart in the position specified by &quot;title_position&quot;.</p>
<p>You should consult the documentation for Graphics::Primitive::TextBox for things like padding and text rotation. If you are adding it to the top and want some padding between it and the plot, you can:</p>

<pre>  $cc-&gt;title-&gt;padding-&gt;bottom(5);
</pre> <h3>title_position</h3>
<p>The position the title will be added. Should be one of north, south, east, west or center as required by Layout::Manager::Compass.</p>
<p>Note that if no angle is set for the title then it will be changed to -1.5707 if the title position is east or west.</p> <h3>width</h3>
<p>Set/Get the width. Defaults to 500.</p> <h2>METHODS</h2> <h3>context_count</h3>
<p>Get a count of contexts.</p> <h3>context_names</h3>
<p>Get a list of context names.</p> <h3>delete_context ($name)</h3>
<p>Remove the context with the specified name.</p> <h3>get_context ($name)</h3>
<p>Get the context with the specified name</p> <h3>set_context ($name, $context)</h3>
<p>Set a context of the specified name.</p> <h3>add_to_datasets</h3>
<p>Add the specified dataset (or arrayref of datasets) to the chart.</p> <h3>dataset_count</h3>
<p>Get a count of datasets.</p> <h3>get_dataset ($index)</h3>
<p>Get the dataset at the specified index.</p> <h3>rendered_data</h3>
<p>Returns the data for this chart as a scalar. Suitable for 'streaming' to a client.</p> <h3>add_to_over_decorations</h3>
<p>Add an over decoration to the list.</p> <h3>get_over_decoration ($index)</h3>
<p>Get the over decoration at the specified index.</p> <h3>over_decoration_count</h3>
<p>Get a count of over decorations.</p> <h3>add_to_contexts</h3>
<p>Add the specified context to the chart.</p> <h3>add_subgraph</h3>
<p>Add a subgraph to this chart.</p> <h3>draw</h3>
<p>Draw this chart.</p> <h3>get_datasets_for_context</h3>
<p>Returns an arrayref containing all datasets for the given context. Used by renderers to get a list of datasets to chart.</p> <h3>add_data ($name, $data)</h3>
<p>Convenience method for adding data to the chart. Can be called one of three ways.</p>
<dl> 
<dt><b>scalar</b></dt> 
<dd>Passing a name and a scalar will append the scalar data to that series' data.  <pre>  $cc-&gt;add_data('Sales', 1234);
  $cc-&gt;add_data('Sales', 1235);
    </pre> <p>This will result in a Series named 'Sales' with two values.</p> </dd> 
<dt><b>arrayref</b></dt> 
<dd>Passing a name and an arrayref works much the same as the scalar method discussed above, but appends the supplied arrayref to the existing one. It may be mixed with the scalar method.  <pre>  $cc-&gt;add_data('Sales', \@some_sales);
  $cc-&gt;add_data('Sales', \@some_more_sales);
  # This works still!
  $cc-&gt;add_data('Sales', 1234);
    </pre> </dd> 
<dt><b>hashref</b></dt> 
<dd>This allows you to pass both keys and values in all at once.  <pre>  $cc-&gt;add_data('Sales', { 2009 =&gt; 1234, 2010 =&gt; 1235 });
  # appends to last call
  $cc-&gt;add_data('Sales', { 2011 =&gt; 1234, 2012 =&gt; 1235 });
    </pre> <p>You may call the hashref version after the scalar or arrayref versions, but you may not add a scalar or arrayref after adding a hashref (as it's not clear what indices should be used for the new data).</p> </dd>
</dl> <h3>set_renderer ($renderer_object, [ $context ]);</h3>
<p>Sets the renderer on the specified context. If no context is provided then 'default' is assumed.</p> <h3>write</h3>
<p>This method is passed through to the underlying driver. It is only necessary that you call this if you manually called &quot;draw&quot; beforehand. You likely want to use &quot;write_output&quot;.</p> <h3>write_output ($path)</h3>
<p>Write the chart output to the specified location. Output is written in the format provided to the constructor (which defaults to Png). Internally calls &quot;draw&quot; for you. If you use this method, do not call &quot;draw&quot; first!</p>

<pre>  $c-&gt;write_output('/path/to/the.png');
</pre> <h3>inside_width</h3>
<p>Get the width available in this container after taking away space for insets and borders.</p> <h3>inside_height</h3>
<p>Get the height available in this container after taking away space for insets and borders.</p> <h2>ISSUES WITH CENTOS</h2>
<p>I've had numerous reports of problems with Chart::Clicker when using CentOS. This problem has usually be solved by updating the version of cairo. I've had reports that upgrading to at least cairo-1.8.8-3 makes thinks work properly.</p>
<p>I hesitate to provide any other data with this because it may get out of date fast. If you have trouble feel free to drop me an email and I'll tell you what I know.</p> <h2>CONTRIBUTORS</h2>
<p>Many thanks to the individuals who have contributed various bits:</p>
<p>Ash Berlin</p>
<p>Brian Cassidy</p>
<p>Guillermo Roditi</p>
<p>Torsten Schoenfeld</p>
<p>Yuval Kogman</p> <h2>SOURCE</h2>
<p>Chart::Clicker is on github:</p>

<pre>  http://github.com/gphat/chart-clicker/tree/master
</pre> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
