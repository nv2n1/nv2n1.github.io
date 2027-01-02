---
title: "Mojo::Pg::Results(3)"
name: "mojo-pg-results"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-pg-results/"
description: "Mojo::Pg::Results – Results"
---

<p>Mojo::Pg::Results – Results</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Pg::Results;
  my $results = Mojo::Pg::Results-&gt;new(sth =&gt; $sth);
  $results-&gt;hashes-&gt;map(sub { $_-&gt;{foo} })-&gt;shuffle-&gt;join("\n")-&gt;say;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Pg::Results is a container for DBD::Pg statement handles used by Mojo::Pg::Database.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Pg::Results implements the following attributes.</p> <h3>db</h3>
<pre>  my $db   = $results-&gt;db;
  $results = $results-&gt;db(Mojo::Pg::Database-&gt;new);
</pre>
<p>Mojo::Pg::Database object these results belong to.</p> <h3>rv</h3>
<pre>  my $rv   = $results-&gt;rv;
  $results = $results-&gt;rv($rv);
</pre>
<p>Return value from DBD::Pg execute methods.</p> <h3>sth</h3>
<pre>  my $sth  = $results-&gt;sth;
  $results = $results-&gt;sth($sth);
</pre>
<p>DBD::Pg statement handle results are fetched from.</p> <h2>METHODS</h2>
<p>Mojo::Pg::Results inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>array</h3>
<pre>  my $array = $results-&gt;array;
</pre>
<p>Fetch one row from &quot;sth&quot; and return it as an array reference.</p> <h3>arrays</h3>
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
<pre>  $results = $results-&gt;expand;
</pre>
<p>Decode &quot;json&quot; and &quot;jsonb&quot; fields automatically to Perl values for all rows.</p>

<pre>  # Expand JSON
  $results-&gt;expand-&gt;hashes-&gt;map(sub { $_-&gt;{foo}{bar} })-&gt;join(&quot;\n&quot;)-&gt;say;
</pre> <h3>finish</h3>
<pre>  $results-&gt;finish;
</pre>
<p>Indicate that you are finished with &quot;sth&quot; and will not be fetching all the remaining rows.</p> <h3>hash</h3>
<pre>  my $hash = $results-&gt;hash;
</pre>
<p>Fetch one row from &quot;sth&quot; and return it as a hash reference.</p> <h3>hashes</h3>
<pre>  my $collection = $results-&gt;hashes;
</pre>
<p>Fetch all rows from &quot;sth&quot; and return them as a Mojo::Collection object containing hash references.</p>

<pre>  # Process all rows at once
  say $results-&gt;hashes-&gt;reduce(sub { $a + $b-&gt;{money} }, 0);
</pre> <h3>new</h3>
<pre>  my $results = Mojo::Pg::Results-&gt;new;
  my $results = Mojo::Pg::Results-&gt;new(sth =&gt; $sth);
  my $results = Mojo::Pg::Results-&gt;new({sth =&gt; $sth});
</pre>
<p>Construct a new Mojo::Pg::Results object.</p> <h3>rows</h3>
<pre>  my $num = $results-&gt;rows;
</pre>
<p>Number of rows.</p> <h3>text</h3>
<pre>  my $text = $results-&gt;text;
</pre>
<p>Fetch all rows from &quot;sth&quot; and turn them into a table with &quot;tablify&quot; in Mojo::Util.</p> <h2>SEE ALSO</h2>
<p>Mojo::Pg, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
