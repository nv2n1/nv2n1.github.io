---
title: "Mojo::SQLite::Results(3)"
name: "mojo-sqlite-results"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-sqlite-results/"
description: "Mojo::SQLite::Results – Results"
---

<p>Mojo::SQLite::Results – Results</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::SQLite::Results;
  my $results = Mojo::SQLite::Results-&gt;new(sth =&gt; $sth);
  $results-&gt;hashes-&gt;map(sub { $_-&gt;{foo} })-&gt;shuffle-&gt;join("\n")-&gt;say;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::SQLite::Results is a container for DBD::SQLite statement handles used by Mojo::SQLite::Database.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::SQLite::Results implements the following attributes.</p> <h3>db</h3>
<pre>  my $db   = $results-&gt;db;
  $results = $results-&gt;db(Mojo::SQLite::Database-&gt;new);
</pre>
<p>Mojo::SQLite::Database object these results belong to.</p> <h3>sth</h3>
<pre>  my $sth  = $results-&gt;sth;
  $results = $results-&gt;sth($sth);
</pre>
<p>DBD::SQLite statement handle results are fetched from.</p> <h2>METHODS</h2>
<p>Mojo::SQLite::Results inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>new</h3>
<pre>  my $results = Mojo::SQLite::Results-&gt;new;
  my $results = Mojo::SQLite::Results-&gt;new(sth =&gt; $sth);
  my $results = Mojo::SQLite::Results-&gt;new({sth =&gt; $sth});
</pre>
<p>Construct a new Mojo::SQLite::Results object.</p> <h3>array</h3>
<pre>  my $array = $results-&gt;array;
</pre>
<p>Fetch next row from &quot;sth&quot; and return it as an array reference. Note that &quot;finish&quot; needs to be called if you are not fetching all the possible rows.</p>

<pre>  # Process one row at a time
  while (my $next = $results-&gt;array) {
    say $next-&gt;[3];
  }
</pre> <h3>arrays</h3>
<pre>  my $collection = $results-&gt;arrays;
</pre>
<p>Fetch all rows from &quot;sth&quot; and return them as a Mojo::Collection object containing array references.</p>

<pre>  # Process all rows at once
  say $results-&gt;arrays-&gt;reduce(sub { $a + $b-&gt;[3] }, 0);
</pre> <h3>columns</h3>
<pre>  my $columns = $results-&gt;columns;
</pre>
<p>Return column names as an array reference.</p>

<pre>  # Names of all columns
  say for @{$results-&gt;columns};
</pre> <h3>expand</h3>
<pre>  $results = $results-&gt;expand(json =&gt; 'some_json');
  $results = $results-&gt;expand(json =&gt; ['some_json','other_json']);
</pre>
<p>Decode specified fields from a particular format to Perl values for all rows. Currently only the &quot;json&quot; text format is recognized. The names must exactly match the column names as returned by &quot;columns&quot;; it is recommended to use explicit aliases in the query for consistent column names.</p>

<pre>  # Expand JSON
  $results-&gt;expand(json =&gt; 'json_field')-&gt;hashes-&gt;map(sub { $_-&gt;{foo}{bar} })-&gt;join(&quot;\n&quot;)-&gt;say;
</pre> <h3>finish</h3>
<pre>  $results-&gt;finish;
</pre>
<p>Indicate that you are finished with &quot;sth&quot; and will not be fetching all the remaining rows.</p> <h3>hash</h3>
<pre>  my $hash = $results-&gt;hash;
</pre>
<p>Fetch next row from &quot;sth&quot; and return it as a hash reference. Note that &quot;finish&quot; needs to be called if you are not fetching all the possible rows.</p>

<pre>  # Process one row at a time
  while (my $next = $results-&gt;hash) {
    say $next-&gt;{money};
  }
</pre> <h3>hashes</h3>
<pre>  my $collection = $results-&gt;hashes;
</pre>
<p>Fetch all rows from &quot;sth&quot; and return them as a Mojo::Collection object containing hash references.</p>

<pre>  # Process all rows at once
  say $results-&gt;hashes-&gt;reduce(sub { $a + $b-&gt;{money} }, 0);
</pre> <h3>last_insert_id</h3>
<pre>  my $id = $results-&gt;last_insert_id;
</pre>
<p>Returns the rowid &lt;https://www.sqlite.org/c3ref/last_insert_rowid.html&gt; of the most recent successful &quot;INSERT&quot;.</p> <h3>rows</h3>
<pre>  my $num = $results-&gt;rows;
</pre>
<p>Number of rows. Note that for &quot;SELECT&quot; statements, this count will not be accurate until all rows have been fetched.</p> <h3>text</h3>
<pre>  my $text = $results-&gt;text;
</pre>
<p>Fetch all rows from &quot;sth&quot; and turn them into a table with &quot;tablify&quot; in Mojo::Util.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book, &quot;dbook@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2015, Dan Book.</p>
<p>This library is free software; you may redistribute it and/or modify it under the terms of the Artistic License version 2.0.</p> <h2>SEE ALSO</h2>
<p>Mojo::SQLite</p>
