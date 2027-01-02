---
title: "Chart(3)"
name: "chart"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chart/"
description: "Chart – a series of charting modules"
---

<p>Chart – a series of charting modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Chart::type;   (type is one of: Points, Lines, Bars, LinesPoints, Composite,
    StackedBars, Mountain, Pie, HorizontalBars, Split, ErrorBars, Pareto, Direction) 
    $obj = Chart::type-&gt;new;
    $obj = Chart::type-&gt;new ( $png_width, $png_height );
    $obj-&gt;set ( $key_1, $val_1, ... ,$key_n, $val_n );
    $obj-&gt;set ( $key_1 =&gt; $val_1,
            ...
            $key_n =&gt; $val_n );
    $obj-&gt;set ( %hash );
    # GIFgraph.pm-style API to produce png formatted charts
    @data = ( \@x_tick_labels, \@dataset1, ... , \@dataset_n );
    $obj-&gt;png ( "filename", \@data );
    $obj-&gt;png ( $filehandle, \@data );
    $obj-&gt;png ( FILEHANDLE, \@data );
    $obj-&gt;cgi_png ( \@data );
    # Graph.pm-style API
    $obj-&gt;add_pt ($label, $val_1, ... , $val_n);
    $obj-&gt;add_dataset ($val_1, ... , $val_n);
    $obj-&gt;png ( "filename" );
    $obj-&gt;png ( $filehandle );
    $obj-&gt;png ( FILEHANDLE );
    $obj-&gt;cgi_png ();
    The similar functions are available for j-peg
    # Retrieve image map information
    $obj-&gt;set ( 'imagemap' =&gt; 'true' );
    $imagemap_ref = $obj-&gt;imagemap_dump ();</code></pre><h2>DESCRIPTION</h2>
<p>Chart helps you to create PNG and JPG images with visualizations of numeric data. This page gives you a summary how to use it. For a more thorough documentation and lots of example code please visit the Chart::Manual.</p> <h3>use-ing Chart</h3>
<p>Okay, so you caught me. There's really no Chart::type module. All of the different chart types (Points, Lines, Bars, LinesPoints, Composite, StackedBars, Pie, Pareto, HorizontalBars, Split, ErrorBars, Direction and Mountain so far) are classes by themselves, each inheriting a bunch of methods from the Chart::Base class. Simply replace the word type with the type of chart you want and you're on your way. For example,</p>

<pre>  use Chart::Lines;
</pre>
<p>would invoke the lines module. Alternatively load all chart types at ones and write:</p>

<pre>  use Chart;
</pre> <h3>Getting an object</h3>
<p>The new method can either be called without arguments, in which case it returns an object with the default image size (400x300 pixels), or you can specify the width and height of the image. Just remember to replace type with the type of graph you want. For example,</p>

<pre>  $obj = Chart::Bars-&gt;new (600,400);
</pre>
<p>would return a Chart::Bars object containing a 600x400 pixel image. New also initializes most of the default variables, which you can subsequently change with the set method.</p> <h3>Setting different options</h3>
<p>This is where the fun begins. Set looks for a hash of keys and values. You can pass it a hash that you've already constructed, like</p>

<pre>  %hash = ( property_name =&gt; 'new value' );
  $obj-&gt;set (%hash);
</pre>
<p>or you can try just constructing the hash inside the set call, like</p>

<pre>  $obj-&gt;set ( property_name =&gt; 'new value' );
</pre>
<p>Chart::Manual::Properties lists all currently supported keys and values.</p> <h3>GIFgraph.pm-style API</h3>
<dl> 
<dt>Sending the image to a file</dt> 
<dd>Invoking the png method causes the graph to be plotted and saved to a file. It takes the name of the output file and a reference to the data as arguments. For example,  <pre>  $obj-&gt;png (&quot;foo.png&quot;, \@data);
    </pre> <p>would plot the data in @data, and the save the image to foo.png. Of course, this then beggars the question &quot;What should @data look like?&quot;. Well, just like GIFgraph, @data should contain references to arrays of data, with the first array reference pointing to an array of x-tick labels. For example,</p>  <pre>  @data = ( [ 'foo', 'bar', 'junk' ],
        [ 30.2,  23.5,  92.1   ] );
    </pre> <p>would set up a graph with one dataset, and three data points in that set. In general, the @data array should look something like</p>  <pre>  @data = ( \@x_tick_labels, \@dataset1, ... , \@dataset_n );
    </pre> <p>And no worries, I make my own internal copy of the data, so that it doesn't mess with yours.</p> </dd> 
<dt>CGI and Chart</dt> 
<dd>Okay, so you're probably thinking, &quot;Do I always have to save these images to disk? What if I want to use Chart to create dynamic images for my web site?&quot; Well, here's the answer to that.  <pre>  $obj-&gt;cgi_png ( \@data );
    </pre> <p>The cgi_png method will print the chart, along with the appropriate http header, to stdout, allowing you to call chart-generating scripts directly from your html pages (ie. with a &lt;lt&gt;img src=image.pl&lt;gt&gt; HTML tag). The @data array should be set up the same way as for the normal png method.</p> </dd>
</dl> <h3>column based API</h3>
<p>You might ask, &quot;But what if I just want to add a few points to the graph, and then display it, without all those references to references?&quot;. Well, friend, the solution is simple. Borrowing the add_pt idea from Matt Kruse's Graph module, you simply make a few calls to the add_pt method, like so:</p>

<pre>    $obj-&gt;add_pt ('foo', 30, 25);
    $obj-&gt;add_pt ('bar', 16, 32);
</pre>
<p>Or, if you want to be able to add entire datasets, simply use the add_dataset method:</p>

<pre>    $obj-&gt;add_dataset ('foo', 'bar');
    $obj-&gt;add_dataset (30, 16);
    $obj-&gt;add_dataset (25, 32);
</pre>
<p>These methods check to make sure that the points and datasets you are adding are the same size as the ones already there. So, if you have two datasets currently stored, and try to add a data point with three different values, it will carp (per the Carp module) an error message. Similarly, if you try to add a dataset with 4 data points, and all the other datasets have 3 data points, it will carp an error message.</p>
<p>Don't forget, when using this API, that I treat the first dataset as a series of x-tick labels. So, in the above examples, the graph would have two x-ticks, labeled 'foo' and 'bar', each with two data points. Pie and ErrorBars handle it different, look at the documentation to see how it works.</p>
<dl> 
<dt>Adding a datafile</dt> 
<dd>You can also add a complete datafile to a chart object. Just use the <b>add_datafile()</b> method.  <pre>    $obj-&gt;add_datafile('file', 'set' or 'pt');
    </pre> <p>file can be the name of the data file or a filehandle. 'set' or 'pt is the type of the datafile. If the parameter is 'set' then each line in the data file has to be a complete data set. The value of the set has to be separated by white spaces. For example the file looks like this:</p>  <pre>    'foo'  'bar'
    30     16
    25     32
    </pre> <p>If the parameter is 'pt', one line has to include all values of one data point separated by white spaces. For example:</p>  <pre>    'foo'  30  25
    'bar'  16  32
    </pre> </dd> 
<dt>Clearing the data</dt> 
<dd>A simple call to the clear_data method empties any values that may have been entered.  <pre>    $obj-&gt;clear_data ();
    </pre> </dd> 
<dt>Getting a copy of the data</dt> 
<dd>If you want a copy of the data that has been added so far, make a call to the get_data method like so:  <pre>        $dataref = $obj-&gt;get_data;
    </pre> <p>It returns (you guessed it!) a reference to an array of references to datasets. So the x-tick labels would be stored as</p>  <pre>        @x_labels = @{$dataref-&gt;[0]};
    </pre> </dd> 
<dt>Sending the image to a file</dt> 
<dd>If you just want to print this chart to a file, all you have to do is pass the name of the file to the <b>png()</b> method.  <pre>    $obj-&gt;png (&quot;foo.png&quot;);
    </pre> </dd> 
<dt>Sending the image to a filehandle</dt> 
<dd>If you want to do something else with the image, you can also pass a filehandle (either a typeglob or a FileHandle object) to png, and it will print directly to that.  <pre>    $obj-&gt;png ($filehandle);
    $obj-&gt;png (FILEHANDLE);
    </pre> </dd> 
<dt>CGI and Chart</dt> 
<dd>Okay, so you're probably thinking (again), &quot;Do I always have to save these images to disk? What if I want to use Chart to create dynamic images for my web site?&quot; Well, here's the answer to that.  <pre>    $obj-&gt;cgi_png ();
    </pre> <p>The cgi_png method will print the chart, along with the appropriate http header, to stdout, allowing you to call chart-generating scripts directly from your html pages (ie. with a &lt;lt&gt;img src=image.pl&lt;gt&gt; HTML tag).</p> </dd> 
<dt>Produce a png image as a scalar</dt> 
<dd>Like <b>scalar_jpeg()</b> the image is produced as a scalar so that the programmer-user can do whatever the heck s/he wants to with it:  <pre>    $obj-scalar_png($dataref)
    </pre> </dd> 
<dt>Produce a jpeg image as a scalar</dt> 
<dd>Like <b>scalar_png()</b> the image is produced as a scalar so that the programmer-user can do whatever the heck s/he wants to with it:  <pre>    $obj-scalar_jpeg($dataref)
    </pre> </dd>
</dl> <h3>Imagemap Support</h3>
<p>Chart can also return the pixel positioning information so that you can create image maps from the pngs Chart generates. Simply set the 'imagemap' option to 'true' before you generate the png, then call the <b>imagemap_dump()</b> method afterwards to retrieve the information. You will be returned a data structure almost identical to the @data array described above to pass the data into Chart.</p>

<pre>    $imagemap_data = $obj-&gt;imagemap_dump ();
</pre>
<p>Instead of single data values, you will be passed references to arrays of pixel information. For Bars, HorizontalBars and StackedBars charts, the arrays will contain two x-y pairs (specifying the upper left and lower right corner of the bar), like so</p>

<pre>    ( $x1, $y1, $x2, $y2 ) = @{ $imagemap_data-&gt;[$dataset][$datapoint] };
</pre>
<p>For Lines, Points, ErrorBars, Split and LinesPoints, the arrays will contain a single x-y pair (specifying the center of the point), like so</p>

<pre>    ( $x, $y ) = @{ $imagemap_data-&gt;[$dataset][$datapoint] };
</pre>
<p>A few caveats apply here. First of all, GD treats the upper-left corner of the png as the (0,0) point, so positive y values are measured from the top of the png, not the bottom. Second, these values will most likely contain long decimal values. GD, of course, has to truncate these to single pixel values. Since I don't know how GD does it, I can't truncate it the same way he does. In a worst-case scenario, this will result in an error of one pixel on your imagemap. If this is really an issue, your only option is to either experiment with it, or to contact Lincoln Stein and ask him. Third, please remember that the 0th dataset will be empty, since that's the place in the @data array for the data point labels.</p> <h2>PLAN</h2>
<p>This module is currently under a complete rebuild, that will take place in two phases. First: rewrite all functionality within a modular architecture and hierarchical property system. This will be accessed via a central API using the so far unutilized Chart module 'my $c = Chart-&gt;new(...);'. This API will have in part different method and property names, but the old API will not be touched. In a second phase we will see hoch much new code can be used by the old modules and which new features can be brought to the legacy parts, which will be than discouraged, but not scrapped.</p> <h2>TO DO</h2>
<ul> <li>Include True Type Fonts</li> <li>Violine and Box plots</li> <li>Add some 3-D graphs.</li>
</ul>
<p>For more please check the TODO file.</p> <h2>BUGS</h2>
<p>Probably quite a few, since it's been completely rewritten. As usual, please mail me with any bugs, patches, suggestions, comments, flames, death threats, etc.</p> <h2>AUTHOR</h2>
<p>David Bonner (dbonner@cs.bu.edu)</p> <h2>MAINTAINER</h2>
<ul> <li>Chart Group (Chart@fs.wettzell.de)</li> <li>Herbert Breunung (lichtkind@cpan.org)</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Gregor Herrmann (gregoa@debian.org)</li> <li>Chris Dolan (chris+rt@chrisdolan.net)</li> <li>(jarmzet@yahoo.com)</li> <li>Ricardo Signes (rjbs@cpan.org)</li> <li>Petr Pisar (ppisar@redhat.com)</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright(c) 1997-1998 by David Bonner, 1999 by Peter Clark, 2001 by the Chart group at BKG-Wettzell. 2022 by Herbert Breunung and Chart group</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
