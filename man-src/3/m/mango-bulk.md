---
title: "Mango::Bulk(3)"
name: "mango-bulk"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-bulk/"
description: "Mango::Bulk – MongoDB bulk operations"
---

<p>Mango::Bulk – MongoDB bulk operations</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::Bulk;
  my $bulk = Mango::Bulk-&gt;new(collection =&gt; $collection);
  $bulk-&gt;insert({foo =&gt; 'bar'})-&gt;insert({foo =&gt; 'baz'})-&gt;execute;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::Bulk is a container for MongoDB bulk operations, all operations will be automatically grouped so they don't exceed &quot;max_bson_size&quot; in Mango.</p> <h2>ATTRIBUTES</h2>
<p>Mango::Bulk implements the following attributes.</p> <h3>collection</h3>
<pre>  my $collection = $bulk-&gt;collection;
  $bulk          = $bulk-&gt;collection(Mango::Collection-&gt;new);
</pre>
<p>Mango::Collection object this bulk operation belongs to.</p> <h3>ordered</h3>
<pre>  my $bool = $bulk-&gt;ordered;
  $bulk    = $bulk-&gt;ordered($bool);
</pre>
<p>Bulk operations are ordered, defaults to a true value.</p> <h2>METHODS</h2>
<p>Mango::Bulk inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>execute</h3>
<pre>  my $results = $bulk-&gt;execute;
</pre>
<p>Execute bulk operations. You can also append a callback to perform operation non-blocking.</p>

<pre>  $bulk-&gt;execute(sub {
    my ($bulk, $err, $results) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>find</h3>
<pre>  $bulk = $bulk-&gt;find({foo =&gt; 'bar'});
</pre>
<p>Query for next update or remove operation.</p> <h3>insert</h3>
<pre>  $bulk = $bulk-&gt;insert({foo =&gt; 'bar'});
</pre>
<p>Insert document.</p> <h3>remove</h3>
<pre>  $bulk = $bulk-&gt;remove;
</pre>
<p>Remove multiple documents.</p> <h3>remove_one</h3>
<pre>  $bulk = $bulk-&gt;remove_one;
</pre>
<p>Remove one document.</p> <h3>update</h3>
<pre>  $bulk = $bulk-&gt;update({foo =&gt; 'bar'});
</pre>
<p>Update multiple documents.</p> <h3>update_one</h3>
<pre>  $bulk = $bulk-&gt;update_one({foo =&gt; 'baz'});
</pre>
<p>Update one document.</p> <h3>upsert</h3>
<pre>  $bulk = $bulk-&gt;upsert;
</pre>
<p>Next update operation will be an &quot;upsert&quot;.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
