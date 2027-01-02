---
title: "Chart::Manual::Methods(3)"
name: "chart-manual-methods"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart-manual-methods/"
description: "Chart::Manual::Methods – user API"
---

<p>Chart::Manual::Methods – user API</p> <h2>OVERVIEW</h2>
<p>This are all methods for the chart user.</p> <h2>ALPHABETICALLY</h2> <h3>add_datafile</h3>
<p>Loads all data of a chart (one or more data sets) from a file. (Works only if no data yet added.) You have to either provide a filename or filehandle (OLD_SCHOOL or $scalar).</p>

<pre>    $graph-&gt;add_dataset( 'file.tsv' );
    $graph-&gt;add_dataset( $file_handle );
    $graph-&gt;add_dataset( FILE_HANDLE );
</pre>
<p>An optional second argument, which defaults to 'set' can change the file format if set to 'pt'. In 'set' mode every row of the file content is fed to &quot;add_dataset&quot;, in 'pt' every row get loaded like via &quot;add_pt&quot;. In other words: 'pt' transposes the data table.</p>

<pre>    $graph-&gt;add_dataset( 'file.tsv', 'pt'  );
</pre>
<p>The arbitrary named text files have to contain one or several rows of numbers. The numbers need to be separated by spaces or tabs (\t) (mixing allowed). Perl style comments or empty lines will be ignored, but rows containing different amount of numbers will cause problems.</p> <h3>add_dataset</h3>
<p>Adding a list of values as one data set. That is one row in the overall data table. The first data set are usually x-axis labels (domain set). Make sure all sets have the same length.</p>

<pre>    $graph-&gt;add_dataset(  1, 2, 3, ...  );
    $graph-&gt;add_dataset( [1, 2, 3, ...] );
</pre>
<p>For instances with Points, Lines or Bars one data set is represented by a set of graphic items (points, bars or line) of one color.</p> <h3>add_pt</h3>
<p>Adds (appends) to each already existing data set one value. That is a column in the overall data table. In this example it adds to set 0 the value 3, to set 1 the 6 and so forth. Make sure that the list lengths matches the number of already existing data sets.</p>

<pre>    $graph-&gt;add_pt(  3, 6, 9, ...  );
    $graph-&gt;add_pt( [3, 6, 9, ...] );
</pre> <h3>cgi_jpeg</h3>
<p>Creates same JPEG image as &quot;jpeg&quot;, but outputs to STDOUT. Since no file name or handle needed, only the optional data argument is acceptable.</p>

<pre>    $graph-&gt;cgi_jpeg( );
    my @data = ([1, 2, 3],   # data set 0
                [3, 4, 5]);  # data set 1 
    $graph-&gt;cgi_jpeg( \@data );
</pre> <h3>cgi_png</h3>
<p>Creates same PNG image as &quot;png&quot;, but outputs to STDOUT. Since no file name or handle needed, only the optional data argument is acceptable.</p>

<pre>    $graph-&gt;cgi_png( );
    
    my $data = [[1, 2, 3],   # data set 0
                [3, 4, 5] ]; # data set 1 
    $graph-&gt;cgi_png( $data );
</pre> <h3>clear_data</h3>
<p>Needs no arguments and deletes all so far added data.</p> <h3>get_data</h3>
<p>Return all data (array of arrays) given to a graph.</p> <h3>imagemap_dump</h3>
<p>When creating a chart for web purposes by &quot;cgi_jpeg&quot; or &quot;cgi_png&quot;, you maybe want the information, where the areas of interests in the image are located, that should react to a users click. (HTML tag map). These areas are bounding boxes around the drawn bars or points. You will get per box the values: x1, y1, x2, y2 in one array. These arrays are again in an Array holding, all boxes from one data set. The highest level array again holds all arrays of all data sets, beginning with index 1.</p>
<p>This method can only be called, if the functionality is activated by setting the property: imagemap to 'true'.</p>

<pre>    $graph-&gt;set( imagemap =&gt; 'true');
    my $image_map = $graph-&gt;imagemap_dump();
    
    say &quot;coordinates of first bar, first data set:&quot;;
    say for @{$image_map-&gt;[1][0]};
</pre> <h3>jpeg</h3>
<p>Creates an JPEG image from given data and properties. Accepts a file name or a file handle (raw or in a SCALAR). The method closes the file handle.</p>

<pre>    $graph-&gt;jpeg( 'image.jpg' );
    $graph-&gt;jpeg( $file_handle );
    $graph-&gt;jpeg( FILE_HANDLE );
    
    $graph-&gt;jpeg( 'image.jpg', $data );
    $graph-&gt;jpeg( 'image.jpg', 'data_file.tsv' );
    $graph-&gt;jpeg( 'image.jpg', $file_handle );
    $graph-&gt;jpeg( 'image.jpg', FILE_HANDLE );
</pre>
<p>The second, optional argument is the data in form of an array of arrays reference. This only works, if there is no data already given to the object. Alternatively the data can also be loaded from a file, just provide the filename or filehandle (modern in SCALAR or old school). Read more about the file format at &quot;add_datafile&quot; and note that this method has another option for loading transposed data tables.</p> <h3>new</h3>
<p>Creates a new chart object. Takes two optional arguments, which are the width and height of the to be produced image in pixels. Defaults for that are 400 x 300.</p>

<pre>    my $graph = Chart::Bars-&gt;new ( );
    my $graph = Chart::Bars-&gt;new (600, 700);
</pre>
<p>Instead of Bars, you can also use: Composite, Direction, ErrorBars, HorizontalBars, Lines, LinesPoints, Mountain, Pareto, Pie, Points, Split and StackedBars. To know more about them read Chart::Manual::Types.</p> <h3>png</h3>
<p>Creates an PNG image from given data and properties. Accepts a file name or a file handle (raw or in a SCALAR). The method closes the file handle.</p>

<pre>    $graph-&gt;png( 'image.png' );
    $graph-&gt;png( $file_handle );
    $graph-&gt;png( FILE_HANDLE );
    
    $graph-&gt;png( 'image.png', $data );
    $graph-&gt;png( 'image.png', 'data_file.tsv' );
    $graph-&gt;png( 'image.png', $file_handle );
    $graph-&gt;png( 'image.png', FILE_HANDLE );
</pre>
<p>The second, optional argument is the data in form of an array of arrays reference. This only works, if there is no data already given to the object. Alternatively the data can also be loaded from a file, just provide the filename or filehandle (modern in SCALAR or old school). Read more about the file format at &quot;add_datafile&quot; and note that this method has another option for loading transposed data tables.</p> <h3>scalar_jpeg</h3>
<p>Creates same JPEG image as &quot;jpeg&quot; but returns the image binary into a variable, not to STDOUT or a file.</p>

<pre>    my $image_binary = $graph-&gt;scalar_jpeg();
    my $image_binary = $graph-&gt;scalar_jpeg( $data );
</pre> <h3>scalar_png</h3>
<p>Creates same PNG image as &quot;png&quot; but returns the image binary into a variable, not to STDOUT or a file.</p>

<pre>    my $image_binary = $graph-&gt;scalar_png();
    my $image_binary = $graph-&gt;scalar_png( $data );
</pre> <h3>set</h3>
<p>Method to change one or more chart properties in hash form.</p>

<pre>  $chart-&gt;set ( property_name =&gt; 'new value', ... );
  $chart-&gt;set ( %properties );
</pre>
<p>Different chart types react to different properties, which are all listed and explained under Chart::Manual::Properties.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2022 Herbert Breunung.</p>
<p>This program is free software; you can redistribute it and/or modify it under same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Herbert Breunung, &lt;lichtkind@cpan.org&gt;</p>
