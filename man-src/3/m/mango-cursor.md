---
title: "Mango::Cursor(3)"
name: "mango-cursor"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-cursor/"
description: "Mango::Cursor – MongoDB cursor"
---

<p>Mango::Cursor – MongoDB cursor</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::Cursor;
  my $cursor = Mango::Cursor-&gt;new(collection =&gt; $collection);
  my $docs   = $cursor-&gt;all;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::Cursor is a container for MongoDB cursors used by Mango::Collection.</p> <h2>ATTRIBUTES</h2>
<p>Mango::Cursor implements the following attributes.</p> <h3>batch_size</h3>
<pre>  my $size = $cursor-&gt;batch_size;
  $cursor  = $cursor-&gt;batch_size(10);
</pre>
<p>Number of documents to fetch in one batch, defaults to 0.</p> <h3>collection</h3>
<pre>  my $collection = $cursor-&gt;collection;
  $cursor        = $cursor-&gt;collection(Mango::Collection-&gt;new);
</pre>
<p>Mango::Collection object this cursor belongs to.</p> <h3>id</h3>
<pre>  my $id  = $cursor-&gt;id;
  $cursor = $cursor-&gt;id(123456);
</pre>
<p>Cursor id.</p> <h3>limit</h3>
<pre>  my $limit = $cursor-&gt;limit;
  $cursor   = $cursor-&gt;limit(10);
</pre>
<p>Limit the number of documents, defaults to 0.</p> <h2>METHODS</h2>
<p>Mango::Cursor inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>add_batch</h3>
<pre>  $cursor = $cursor-&gt;add_batch($docs);
</pre>
<p>Add batch of documents to cursor.</p> <h3>all</h3>
<pre>  my $docs = $cursor-&gt;all;
</pre>
<p>Fetch all documents at once. You can also append a callback to perform operation non-blocking.</p>

<pre>  $cursor-&gt;all(sub {
    my ($cursor, $err, $docs) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>next</h3>
<pre>  my $doc = $cursor-&gt;next;
</pre>
<p>Fetch next document. You can also append a callback to perform operation non-blocking.</p>

<pre>  $cursor-&gt;next(sub {
    my ($cursor, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>rewind</h3>
<pre>  $cursor-&gt;rewind;
</pre>
<p>Rewind cursor and kill it on the server. You can also append a callback to perform operation non-blocking.</p>

<pre>  $cursor-&gt;rewind(sub {
    my ($cursor, $err) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>num_to_return</h3>
<pre>  my $num = $cursor-&gt;num_to_return;
</pre>
<p>Number of results to return with next &quot;QUERY&quot; or &quot;GET_MORE&quot; operation based on &quot;batch_size&quot; and &quot;limit&quot;.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
