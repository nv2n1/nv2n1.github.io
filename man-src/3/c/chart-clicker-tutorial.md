---
title: "Chart::Clicker::Tutorial(3)"
name: "chart-clicker-tutorial"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-clicker-tutorial/"
description: "Chart::Clicker::Tutorial – A Tutorial for using Chart::Clicker"
---

<p>Chart::Clicker::Tutorial – A Tutorial for using Chart::Clicker</p> <h2>VERSION</h2>
<p>version 2.90</p> <h2>DESCRIPTION</h2>
<p>This document aims to provide a tutorial for using Chart::Clicker.</p> <h2>EXAMPLES</h2> <h3>Simple chart from a single data source</h3>
<pre>    # grab the needed modules
    use Chart::Clicker;
    use Chart::Clicker::Data::Series;
    use Chart::Clicker::Data::DataSet;
    # build the chart
    my $chart = Chart::Clicker-&gt;new;
    # build the series (static here, will usually be supplied arrayrefs from elsewhere)
    my $series = Chart::Clicker::Data::Series-&gt;new(
        keys    =&gt;      [ 1,2,3,4,5 ],
        values  =&gt;      [ 52,74,52,82,14 ],
    );
    # build the dataset
    my $dataset = Chart::Clicker::Data::DataSet-&gt;new(
        series  =&gt;      [ $series ],
    );
    # add the dataset to the chart
    $chart-&gt;add_to_datasets($dataset);
    # write the chart to a file
    $chart-&gt;write_output('chart.png');
</pre> <h3>Simple chart from multiple data sources</h3>
<pre>    use Chart::Clicker;
    use Chart::Clicker::Data::Series;
    use Chart::Clicker::Data::DataSet;
    my $chart = Chart::Clicker-&gt;new;
    # start an array that will hold the series data
    my $series1 = Chart::Clicker::Data::Series-&gt;new(
        keys    =&gt;      [ 1,2,3,4,5 ],
        values  =&gt;      [ 52,74,52,82,14 ]
    );
    my $series2 = Chart::Clicker::Data::Series-&gt;new(
        keys    =&gt;      [ 1,2,3,4,5 ],
        values  =&gt;      [ 34,67,89,45,67 ]
    );
    # add the array of series data to the dataset
    my $dataset = Chart::Clicker::Data::DataSet-&gt;new(
        series  =&gt; [ $series1, $series2 ]
    );
    $chart-&gt;add_to_datasets($dataset);
    $chart-&gt;write_output('chart.png');
</pre> <h3>Simple chart with multiple data sources and custom colors</h3>
<pre>    use Chart::Clicker;
    use Chart::Clicker::Data::Series;
    use Chart::Clicker::Data::DataSet;
    # some new modules, these are only needed if you want to monkey with color changing
    use Graphics::Color::RGB;
    use Chart::Clicker::Drawing::ColorAllocator;
    # build the color allocator
    my $ca = Chart::Clicker::Drawing::ColorAllocator-&gt;new;
    # this hash is simply here to make things readable and cleaner, you can always call G::C::R inline
    my $red = Graphics::Color::RGB-&gt;new({
        red =&gt; .75, green =&gt; 0, blue =&gt; 0, alpha =&gt; .8
    });
    my $green = Graphics::Color::RGB-&gt;new({
        red =&gt; 0,green =&gt; .75, blue=&gt; 0, alpha=&gt; .8
    });
    my $blue = Graphics::Color::RGB-&gt;new({
        red =&gt; 0, green =&gt; 0, blue =&gt; .75, alpha =&gt; .8
    }),
    my $chart = Chart::Clicker-&gt;new;
    # Create an empty dataset that we can add to
    my $dataset = Chart::Clicker::Data::DataSet-&gt;new;
    $dataset-&gt;add_to_series(Chart::Clicker::Data::Series-&gt;new(
        keys    =&gt; [ 1,2,3,4,5 ],
        values  =&gt; [ 52,74,52,82,14 ]
    ));
    # add a color - note that the order of colors and the order of the
    # series must match, the first series will use the first color and so on
    # see contexts and axes for alternate ways of doing this
    $ca-&gt;add_to_colors($blue);
    $dataset-&gt;add_to_series(Chart::Clicker::Data::Series-&gt;new(
        keys    =&gt;  [ 1,2,3,4,5 ],
        values   =&gt;  [ 34,67,89,45,67 ]
    ));
    # add a second color
    $ca-&gt;add_to_colors($red);
    $dataset-&gt;add_to_series(Chart::Clicker::Data::Series-&gt;new(
        keys    =&gt;  [ 1,2,3,4,5 ],
        values  =&gt;  [ 11,22,33,44,55 ]
    ));
    # add a third color
    $ca-&gt;add_to_colors($green);
    $chart-&gt;add_to_datasets($dataset);
    # assign the color allocator to the chart
    $chart-&gt;color_allocator($ca);
    $chart-&gt;write_output('chart.png');
</pre> <h3>Example 4 : Simple chart with a different render type</h3>
<pre>    use Chart::Clicker;
    use Chart::Clicker::Data::Series;
    use Chart::Clicker::Data::DataSet;
    # add in the module of the renerer(s) you want to use
    use Chart::Clicker::Renderer::Area;
    my $chart = Chart::Clicker-&gt;new;
    my $series = Chart::Clicker::Data::Series-&gt;new(
        keys    =&gt; [ 1,2,3,4,5 ],
        values  =&gt; [ 52,74,52,82,14 ]
    );
    my $dataset = Chart::Clicker::Data::DataSet-&gt;new(
        series  =&gt; [ $series ]
    );
    $chart-&gt;add_to_datasets($dataset);
    # build the renderer to use
    my $renderer = Chart::Clicker::Renderer::Area-&gt;new(
        opacity =&gt; .75,
    );
    # assign the renderer to the default context
    $chart-&gt;set_renderer($renderer);
    $chart-&gt;write_output('chart.png');
</pre> <h3>Example 5 : Width and Height</h3>
<pre>  my $chart = Chart::Clicker-&gt;new(width =&gt; 1024, height =&gt; 768);
</pre> <h3>Example 6 : PDF (or SVG or PS)</h3>
<pre>  my $chart = Chart::Clicker-&gt;new(format =&gt; 'pdf');
  # Create the rest of your chart normally
  $chart-&gt;write_output('chart.pdf');
</pre> <h3>Example 7 : Hide the Legend and X-Axis</h3>
<pre>  my $chart = Chart::Clicker-&gt;new;
  # hide the legend
  $chart-&gt;legend-&gt;visible(0);
  # hide the X-Axis
  $chart-&gt;get_context('default')-&gt;domain_axis-&gt;hidden(1);
</pre> <h3>Example 8 : Change the display format of the Y-Axis</h3>
<pre>  my $chart = Chart::Clicker-&gt;new;
  # a sprintf format to have 3 decimal places showing on the Y-Axis
  $chart-&gt;get_context('default')-&gt;range_axis-&gt;format('%.3f');
</pre> <h2>DISCLAIMER</h2>
<p>This is a work in progress. If you find errors or would like to make contributions, drop me a line!</p> <h2>AUTHOR</h2>
<p>Cory G Watson &lt;gphat@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Cory G Watson.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
