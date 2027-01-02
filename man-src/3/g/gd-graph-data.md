---
title: "GD::Graph::Data(3)"
name: "gd-graph-data"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-graph-data/"
description: "GD::Graph::Data – Data set encapsulation for GD::Graph"
---

<p>GD::Graph::Data – Data set encapsulation for GD::Graph</p> <h2>SYNOPSIS</h2>
<pre><code>use GD::Graph::Data;</code></pre><h2>DESCRIPTION</h2>
<p>This module encapsulates the data structure that is needed for GD::Graph and friends. An object of this class contains a list of X values, and a number of lists of corresponding Y values. This only really makes sense if the Y values are numerical, but you can basically store anything. Undefined values have a special meaning to GD::Graph, so they are treated with care when stored.</p>
<p>Many of the methods of this module are intended for internal use by GD::Graph and the module itself, and will most likely not be useful to you. Many won't even <i>seem</i> useful to you...</p> <h2>EXAMPLES</h2>
<pre>  use GD::Graph::Data;
  use GD::Graph::bars;
  my $data = GD::Graph::Data-&gt;new();
  $data-&gt;read(file =&gt; '/data/sales.dat', delimiter =&gt; ',');
  $data = $data-&gt;copy(wanted =&gt; [2, 4, 5]);
  # Add the newer figures from the database
  use DBI;
  # do DBI things, like connecting to the database, statement
  # preparation and execution
  while (@row = $sth-&gt;fetchrow_array)
  {
      $data-&gt;add_point(@row);
  }
  my $chart = GD::Graph::bars-&gt;new();
  my $gd = $chart-&gt;plot($data);
</pre>
<p>or for quick changes to legacy code</p>

<pre>  # Legacy code builds array like this
  @data = ( [qw(Jan Feb Mar)], [1, 2, 3], [5, 4, 3], [6, 3, 7] );
  # And we quickly need to do some manipulations on that
  my $data = GD::Graph::Data-&gt;new();
  $data-&gt;copy_from(\@data);
  # And now do all the new stuff that's wanted.
  while (@foo = bar_baz())
  {
      $data-&gt;add_point(@foo);
  }
</pre> <h2>METHODS</h2> <h3>$data = GD::Graph::Data-&gt;<b>new()</b></h3>
<p>Create a new GD::Graph::Data object.</p> <h3>$data-&gt;set_x($np, $value);</h3>
<p>Set the X value of point <i></i><i>$np</i><i></i> to <i></i><i>$value</i><i></i>. Points are numbered starting with 0. You probably will never need this. Returns undef on failure.</p> <h3>$data-&gt;get_x($np)</h3>
<p>Get the X value of point <i></i><i>$np</i><i></i>. See &quot;set_x&quot;.</p> <h3>$data-&gt;set_y($nd, $np, $value);</h3>
<p>Set the Y value of point <i></i><i>$np</i><i></i> in data set <i></i><i>$nd</i><i></i> to <i></i><i>$value</i><i></i>. Points are numbered starting with 0, data sets are numbered starting with 1. You probably will never need this. Returns undef on failure.</p> <h3>$data-&gt;get_y($nd, $np)</h3>
<p>Get the Y value of point <i></i><i>$np</i><i></i> in data set <i></i><i>$nd</i><i></i>. See &quot;set_y&quot;. This will return undef on an error, but the fact that it returns undef does not mean there was an error (since undefined values can be stored, and therefore returned).</p> <h3>$data-&gt;get_y_cumulative($nd, $np)</h3>
<p>Get the cumulative value of point <i></i><i>$np</i><i></i> in data set&lt;$nd&gt;. The cumulative value is obtained by adding all the values of the points <i></i><i>$np</i><i></i> in the data sets 1 to <i></i><i>$nd</i><i></i>.</p> <h3>$data-&gt;get_min_max_x</h3>
<p>Returns a list of the minimum and maximum x value or the empty list on failure.</p> <h3>$data-&gt;get_min_max_y($nd)</h3>
<p>Returns a list of the minimum and maximum y value in data set $nd or the empty list on failure.</p> <h3>$data-&gt;<b>get_min_max_y_all()</b></h3>
<p>Returns a list of the minimum and maximum y value in all data sets or the empty list on failure.</p> <h3>$data-&gt;add_point($X, $Y1, $Y2 ...)</h3>
<p>Adds a point to the data set. The base for the addition is the current number of X values. This means that if you have a data set with the contents</p>

<pre>  (X1,  X2)
  (Y11, Y12)
  (Y21)
  (Y31, Y32, Y33, Y34)
</pre>
<p>a $data-&gt;add_point(Xx, Y1x, Y2x, Y3x, Y4x) will result in</p>

<pre>  (X1,    X2,    Xx )
  (Y11,   Y12,   Y1x)
  (Y21,   undef, Y2x)
  (Y31,   Y32,   Y3x,  Y34)
  (undef, undef, Y4x)
</pre>
<p>In other words: beware how you use this. As long as you make sure that all data sets are of equal length, this method is safe to use.</p> <h3>$data-&gt;<b>num_sets()</b></h3>
<p>Returns the number of data sets.</p> <h3>$data-&gt;<b>num_points()</b></h3>
<p>In list context, returns a list with its first element the number of X values, and the subsequent elements the number of respective Y values for each data set. In scalar context returns the number of points that have an X value set, i.e. the number of data sets that would result from a call to &quot;make_strict&quot;.</p> <h3>$data-&gt;<b>x_values()</b></h3>
<p>Return a list of all the X values.</p> <h3>$data-&gt;y_values($nd)</h3>
<p>Return a list of the Y values for data set <i></i><i>$nd</i><i></i>. Data sets are numbered from 1. Returns the empty list if $nd is out of range, or if the data set at $nd is empty.</p> <h3>$data-&gt;<b>reset()</b> OR GD::Graph::Data-&gt;<b>reset()</b></h3>
<p>As an object method: Reset the data container, get rid of all data and error messages. As a class method: get rid of accumulated error messages and possible other crud.</p> <h3>$data-&gt;<b>make_strict()</b></h3>
<p>Make all data set lists the same length as the X list by truncating data sets that are too long, and filling data sets that are too short with undef values. always returns a true value.</p> <h3>$data-&gt;cumulate(preserve_undef =&gt; boolean)</h3>
<p>The <b>cumulate</b> parameter will summarise the Y value sets as follows: the first Y value list will be unchanged, the second will contain a sum of the first and second, the third will contain the sum of first, second and third, and so on. Returns undef on failure.</p>
<p>if the argument <i>preserve_undef</i> is set to a true value, then the sum of exclusively undefined values will be preserved as an undefined value. If it is not present or a false value, undef will be treated as zero. Note that this still will leave undefined values in the first data set alone.</p>
<p>Note: Any non-numerical defined Y values will be treated as 0, but you really shouldn't be using this to store that sort of Y data.</p> <h3>$data-&gt;wanted(indexes)</h3>
<p>Removes all data sets except the ones in the argument list. It will also reorder the data sets in the order given. Returns undef on failure.</p>
<p>To remove all data sets except the first, sixth and second, in that order:</p>

<pre>  $data-&gt;wanted(1, 6, 2) or die $data-&gt;error;
</pre> <h3>$data-&gt;reverse</h3>
<p>Reverse the order of the data sets.</p> <h3>$data-&gt;copy_from($data_ref)</h3>
<p>Copy an 'old' style GD::Graph data structure or another GD::Graph::Data object into this object. This will remove the current data. Returns undef on failure.</p> <h3>$data-&gt;<b>copy()</b></h3>
<p>Returns a copy of the object, or undef on failure.</p> <h3>$data-&gt;read(<i>arguments</i>)</h3>
<p>Read a data set from a file. This will remove the current data. returns undef on failure. This method uses the standard module Text::ParseWords to parse lines. If you don't have this for some odd reason, don't use this method, or your program will die.</p>
<p><b>Data file format</b>: The default data file format is tab separated data (which can be changed with the delimiter argument). Comment lines are any lines that start with a #. In the following example I have replaced literal tabs with &lt;tab&gt; for clarity</p>

<pre>  # This is a comment, and will be ignored
  Jan&lt;tab&gt;12&lt;tab&gt;24
  Feb&lt;tab&gt;13&lt;tab&gt;37
  # March is missing
  Mar&lt;tab&gt;&lt;tab&gt;
  Apr&lt;tab&gt;9&lt;tab&gt;18
</pre>
<p>Valid arguments are:</p>
<p><i>file</i>, mandatory. The file name of the file to read from, or a reference to a file handle or glob.</p>

<pre>  $data-&gt;read(file =&gt; '/data/foo.dat') or die $data-&gt;error;
  $data-&gt;read(file =&gt; \*DATA) or die $data-&gt;error;
  $data-&gt;read(file =&gt; $file_handle) or die $data-&gt;error;
</pre>
<p><i>no_comment</i>, optional. Give this a true value if you don't want lines with an initial # to be skipped.</p>

<pre>  $data-&gt;read(file =&gt; '/data/foo.dat', no_comment =&gt; 1);
</pre>
<p><i>delimiter</i>, optional. A regular expression that will become the delimiter instead of a single tab.</p>

<pre>  $data-&gt;read(file =&gt; '/data/foo.dat', delimiter =&gt; '\s+');
  $data-&gt;read(file =&gt; '/data/foo.dat', delimiter =&gt; qr/\s+/);
</pre> <h3>$data-&gt;<b>error()</b> OR GD::Graph::Data-&gt;<b>error()</b></h3>
<p>Returns a list of all the errors that the current object has accumulated. In scalar context, returns the last error. If called as a class method it works at a class level.</p>
<p>This method is inherited, see GD::Graph::Error for more information.</p> <h3>$data-&gt;<b>has_error()</b> OR GD::Graph::Data-&gt;<b>has_error()</b></h3>
<p>Returns true if the object (or class) has errors pending, false if not. In some cases (see &quot;copy&quot;) this is the best way to check for errors.</p>
<p>This method is inherited, see GD::Graph::Error for more information.</p> <h2>NOTES</h2>
<p>As with all Modules for Perl: Please stick to using the interface. If you try to fiddle too much with knowledge of the internals of this module, you could get burned. I may change them at any time. Specifically, I probably won't always keep this implemented as an array reference.</p> <h2>AUTHOR</h2>
<p>Martien Verbruggen &lt;mgjv@tradingpost.com.au&gt;</p> <h3>Copyright</h3>
<p>(c) Martien Verbruggen.</p>
<p>All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>GD::Graph, GD::Graph::Error</p>
