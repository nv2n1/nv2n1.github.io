---
title: "Catalyst::View::CSV(3)"
name: "catalyst-view-csv"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-view-csv/"
description: "Catalyst::View::CSV – CSV view class"
---

<p>Catalyst::View::CSV – CSV view class</p> <h2>SYNOPSIS</h2>
<pre><code>    # Create MyApp::View::CSV using the helper:
    script/create.pl view CSV CSV
    # Create MyApp::View::CSV manually:
    package MyApp::View::CSV;
    use base qw ( Catalyst::View::CSV );
    __PACKAGE__-&gt;config ( sep_char =&gt; ",", suffix =&gt; "csv" );
    1;
    # Return a CSV view from a controller:
    $c-&gt;stash ( columns =&gt; [ qw ( Title Date ) ],
                cursor =&gt; $c-&gt;model ( "FilmDB::Film" )-&gt;cursor,
                current_view =&gt; "CSV" );
    # or
    $c-&gt;stash ( columns =&gt; [ qw ( Title Date ) ],
                data =&gt; [
                  [ "Dead Poets Society", "1989" ],
                  [ "Stage Beauty", "2004" ],
                  ...
                ],
                current_view =&gt; "CSV" );</code></pre><h2>DESCRIPTION</h2>
<p>Catalyst::View::CSV provides a Catalyst view that generates CSV files.</p>
<p>You can use either a Perl array of arrays, an array of hashes, an array of objects, or a database cursor as the source of the CSV data. For example:</p>

<pre>    my $data = [
      [ &quot;Dead Poets Society&quot;, &quot;1989&quot; ],
      [ &quot;Stage Beauty&quot;, &quot;2004&quot; ],
      ...
    ];
    $c-&gt;stash ( data =&gt; $data );
</pre>
<p>or</p>

<pre>    my $resultset = $c-&gt;model ( &quot;FilmDB::Film&quot; )-&gt;search ( ... );
    $c-&gt;stash ( cursor =&gt; $resultset-&gt;cursor );
</pre>
<p>The CSV file is generated using Text::CSV.</p> <h2>FILENAME</h2>
<p>The filename for the generated CSV file defaults to the last segment of the request URI plus a &quot;.csv&quot; suffix. For example, if the request URI is &quot;http://localhost:3000/report&quot; then the generated CSV file will be named &quot;report.csv&quot;.</p>
<p>You can use the &quot;suffix&quot; configuration parameter to specify the suffix of the generated CSV file. You can also use the &quot;filename&quot; stash parameter to specify the filename on a per-request basis.</p> <h2>CONFIGURATION PARAMETERS</h2> <h3>suffix</h3>
<p>The filename suffix that will be applied to the generated CSV file. Defaults to &quot;csv&quot;. For example, if the request URI is &quot;http://localhost:3000/report&quot; then the generated CSV file will be named &quot;report.csv&quot;.</p>
<p>Set to &quot;undef&quot; to prevent any manipulation of the filename suffix.</p> <h3>charset</h3>
<p>The character set stated in the MIME type of the downloaded CSV file. Defaults to &quot;utf-8&quot;.</p> <h3>content_type</h3>
<p>The Content-Type header to be set for the downloaded file. Defaults to &quot;text/csv&quot;.</p> <h3>eol, quote_char, sep_char, etc.</h3>
<p>Any remaining configuration parameters are passed directly to Text::CSV.</p> <h2>STASH PARAMETERS</h2> <h3>data</h3>
<p>An array containing the literal data to be included in the generated CSV file. For example:</p>

<pre>    # Array of arrays
    my $data = [
      [ &quot;Dead Poets Society&quot;, &quot;1989&quot; ],
      [ &quot;Stage Beauty&quot;, &quot;2004&quot; ],
    ];
    $c-&gt;stash ( data =&gt; $data );
</pre>
<p>or</p>

<pre>    # Array of hashes
    my $columns = [ qw ( Title Date ) ];
    my $data = [
      { Title =&gt; &quot;Dead Poets Society&quot;, Date =&gt; 1989 },
      { Title =&gt; &quot;Stage Beauty&quot;, Date =&gt; 2004 },
    ];
    $c-&gt;stash ( data =&gt; $data, columns =&gt; $columns );
</pre>
<p>or</p>

<pre>    # Array of objects
    my $columns = [ qw ( Title Date ) ];
    my $data = [
      Film-&gt;new ( Title =&gt; &quot;Dead Poets Society&quot;, Date =&gt; 1989 ),
      Film-&gt;new ( Title =&gt; &quot;Stage Beauty&quot;, Date =&gt; 2004 ),
    ];
    $c-&gt;stash ( data =&gt; $data, columns =&gt; $columns );
</pre>
<p>will all (assuming the default configuration parameters) generate the CSV file body:</p>

<pre>    &quot;Dead Poets Society&quot;,1989
    &quot;Stage Beauty&quot;,2004
</pre>
<p>You must specify either &quot;data&quot; or &quot;cursor&quot;.</p> <h3>cursor</h3>
<p>A database cursor providing access to the data to be included in the generated CSV file. If you are using DBIx::Class, then you can obtain a cursor from any result set using the &quot;cursor()&quot; method. For example:</p>

<pre>    my $resultset = $c-&gt;model ( &quot;FilmDB::Film&quot; )-&gt;search ( ... );
    $c-&gt;stash ( cursor =&gt; $resultset-&gt;cursor );
</pre>
<p>You must specify either &quot;data&quot; or &quot;cursor&quot;. For large data sets, using a cursor may be more efficient since it avoids copying the whole data set into memory.</p> <h3>columns</h3>
<p>An optional list of column headings. For example:</p>

<pre>    $c-&gt;stash ( columns =&gt; [ qw ( Title Date ) ] );
</pre>
<p>will produce the column heading row:</p>

<pre>    Title,Date
</pre>
<p>If no column headings are provided, the CSV file will be generated without a header row (and the MIME type attributes will indicate that no header row is present).</p>
<p>If you are using literal data in the form of an <b>array of hashes</b> or an <b>array of objects</b>, then you must specify &quot;columns&quot;. You do not need to specify &quot;columns&quot; when using literal data in the form of an <b>array of arrays</b>, or when using a database cursor.</p>
<p>Extracting the column names from a DBIx::Class result set is surprisingly non-trivial. The closest approximation is</p>

<pre>    $c-&gt;stash ( columns =&gt; $resultset-&gt;result_source-&gt;columns );
</pre>
<p>This will use the column names from the primary result source associated with the result set. If you are doing anything even remotely sophisticated, then this will not be what you want. There does not seem to be any supported way to properly extract a list of column names from the result set itself.</p> <h3>filename</h3>
<p>An optional filename for the generated CSV file. For example:</p>

<pre>    $c-&gt;stash ( data =&gt; $data, filename =&gt; &quot;films.csv&quot; );
</pre>
<p>If this is not specified, then the filename will be generated from the request URI and the &quot;suffix&quot; configuration parameter as described above.</p> <h2>AUTHOR</h2>
<p>Michael Brown &lt;mbrown@fensystems.co.uk&gt;</p> <h2>LICENSE</h2>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
