---
title: "Mango::Cursor::Query(3)"
name: "mango-cursor-query"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-cursor-query/"
description: "Mango::Cursor::Query – MongoDB query cursor"
---

<p>Mango::Cursor::Query – MongoDB query cursor</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::Cursor::Query;
  my $cursor = Mango::Cursor::Query-&gt;new(collection =&gt; $collection);
  my $docs   = $cursor-&gt;all;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::Cursor::Query is a container for MongoDB query cursors used by Mango::Collection.</p> <h2>ATTRIBUTES</h2>
<p>Mango::Cursor::Query inherits all attributes from Mango::Cursor and implements the following new ones.</p> <h3>await_data</h3>
<pre>  my $await = $cursor-&gt;await_data;
  $cursor   = $cursor-&gt;await_data(1);
</pre>
<p>Await data.</p> <h3>comment</h3>
<pre>  my $comment = $cursor-&gt;comment;
  $cursor     = $cursor-&gt;comment('Fun query!');
</pre>
<p>A comment to identify query.</p> <h3>fields</h3>
<pre>  my $fields = $cursor-&gt;fields;
  $cursor    = $cursor-&gt;fields({foo =&gt; 1});
</pre>
<p>Select fields from documents.</p> <h3>hint</h3>
<pre>  my $hint = $cursor-&gt;hint;
  $cursor  = $cursor-&gt;hint({foo =&gt; 1});
</pre>
<p>Force a specific index to be used.</p> <h3>max_scan</h3>
<pre>  my $max = $cursor-&gt;max_scan;
  $cursor = $cursor-&gt;max_scan(500);
</pre>
<p>Limit the number of documents to scan.</p> <h3>max_time_ms</h3>
<pre>  my $max = $cursor-&gt;max_time_ms;
  $cursor = $cursor-&gt;max_time_ms(500);
</pre>
<p>Timeout for query in milliseconds.</p> <h3>query</h3>
<pre>  my $query = $cursor-&gt;query;
  $cursor   = $cursor-&gt;query({foo =&gt; 'bar'});
</pre>
<p>Original query.</p> <h3>read_preference</h3>
<pre>  my $pref = $cursor-&gt;read_preference;
  $cursor  = $cursor-&gt;read_preference({mode =&gt; 'SECONDARY'});
</pre>
<p>Read preference.</p> <h3>skip</h3>
<pre>  my $skip = $cursor-&gt;skip;
  $cursor  = $cursor-&gt;skip(5);
</pre>
<p>Number of documents to skip, defaults to 0.</p> <h3>snapshot</h3>
<pre>  my $snapshot = $cursor-&gt;snapshot;
  $cursor      = $cursor-&gt;snapshot(1);
</pre>
<p>Use snapshot mode.</p> <h3>sort</h3>
<pre>  my $sort = $cursor-&gt;sort;
  $cursor  = $cursor-&gt;sort({foo =&gt; 1});
  $cursor  = $cursor-&gt;sort(bson_doc(foo =&gt; 1, bar =&gt; -1));
</pre>
<p>Sort documents, the order of keys matters.</p> <h3>tailable</h3>
<pre>  my $tailable = $cursor-&gt;tailable;
  $cursor      = $cursor-&gt;tailable(1);
</pre>
<p>Tailable cursor.</p> <h2>METHODS</h2>
<p>Mango::Cursor::Query inherits all methods from Mango::Cursor and implements the following new ones.</p> <h3>build_query</h3>
<pre>  my $query = $cursor-&gt;build_query;
  my $query = $cursor-&gt;build_query($explain);
</pre>
<p>Generate final query with cursor attributes.</p> <h3>clone</h3>
<pre>  my $clone = $cursor-&gt;clone;
</pre>
<p>Clone cursor.</p> <h3>count</h3>
<pre>  my $count = $cursor-&gt;count;
</pre>
<p>Count number of documents this cursor can return. You can also append a callback to perform operation non-blocking.</p>

<pre>  $cursor-&gt;count(sub {
    my ($cursor, $err, $count) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>distinct</h3>
<pre>  my $values = $cursor-&gt;distinct('foo');
</pre>
<p>Get all distinct values for key. You can also append a callback to perform operation non-blocking.</p>

<pre>  $cursor-&gt;distinct(foo =&gt; sub {
    my ($cursor, $err, $values) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>explain</h3>
<pre>  my $doc = $cursor-&gt;explain;
</pre>
<p>Provide information on the query plan. You can also append a callback to perform operation non-blocking.</p>

<pre>  $cursor-&gt;explain(sub {
    my ($cursor, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
