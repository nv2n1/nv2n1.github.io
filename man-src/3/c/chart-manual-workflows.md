---
title: "Chart::Manual::Workflows(3)"
name: "chart-manual-workflows"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-manual-workflows/"
description: "Chart::Manual::Workflows – different ways to create charts"
---

<p>Chart::Manual::Workflows – different ways to create charts</p> <h2>OVERVIEW</h2>
<p>Four of the five major steps in creating a chart image are fixed in their order. First you have to load the module, secondly create create the object. After that you <br/> may change some properties. And always as a last step you create the image, no matter if the output goes to STDOUT or into a file.</p>
<p>The only flexibility lies in how you prefer to provide the data. And here you have three options. Most commonly you add one data set at the time, which could be also understood as a row of the complete data table. Second option is to build the table column by column. Thirdly you can drop the complete table at once, either by reference to a data structure or a file containing the data. The last option is closed if you already given the object data. It is not advisable to reuse a chart object for further image creation outside of modern art projects.</p> <h2>STEPS</h2>
<p>Most steps are already explained elsewhere and the OVERVIEW just links there. The missing bits are layed out here.</p> <h3>use Chart</h3>
<p>As with any other Modul you have to:</p>

<pre>  use Chart::[Type];
</pre>
<p>Type being a placeholder for a name of a chart type, which are: Bars, Composite, Direction, ErrorBars, HorizontalBars, Lines, LinesPoints, Mountain, Pareto, Pie, Points, Split, StackedBars. To know more about them read Chart::Manual::Types.</p>
<p>Alternatively write to load all chart types at ones with</p>

<pre>  use Chart;
</pre>
<p>Both are not importing any symbols in your name space but load Carp and GD.</p> <h3>drop data</h3>
<p>All the methods listed in the last section, that create the final image, take as an optional, second argument data. This data may be delivered either as a reference to an array of arrays:</p>

<pre>    my $data = [ [ 1, 4, 3 ... ], # data set 0
                 [ 5, 8, 2 ... ], # data set 1
                 ...
    ];
    $graph-&gt;png( 'file.png', $data );
</pre>
<p>or in form of a file. Then the argument has to be a file name or a file handle (old school as in &quot;FILE&quot; or modern as in $FH). Alternatively use the method add_datafile.</p> <h3>data files</h3>
<p>Are arbitrary named text files containing one or several rows of numbers, which have to be separated by spaces or tabs (\t) (mixing allowed). Perl style comments or empty lines will be ignored, but rows containing different amount of numbers will cause problems.</p> <h3>create image</h3>
<p>Currently we support only images in the PNG and JPEG format. The methods to create them are named straight forwardly: -&gt;png and -&gt;jpeg. Both take the same arguments and produce image files. For shell scripting or web programming you need the image binary, which you get with: -&gt;cgi_png or -&gt;cgi_jpeg. Some users might even want the GD object for further processing by your perl programm. In that case please use: -&gt;scalar_png or -&gt;scalar_jpeg.</p>
<p>After having created a chart for web purposes, you also might want to utilize imagemap_dump.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2022 Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p>
