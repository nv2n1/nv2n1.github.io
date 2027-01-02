---
title: "Mango::Collection(3)"
name: "mango-collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-collection/"
description: "Mango::Collection – MongoDB collection"
---

<p>Mango::Collection – MongoDB collection</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::Collection;
  my $collection = Mango::Collection-&gt;new(db =&gt; $db);
  my $cursor     = $collection-&gt;find({foo =&gt; 'bar'});</code></pre><h2>DESCRIPTION</h2>
<p>Mango::Collection is a container for MongoDB collections used by Mango::Database.</p> <h2>ATTRIBUTES</h2>
<p>Mango::Collection implements the following attributes.</p> <h3>db</h3>
<pre>  my $db      = $collection-&gt;db;
  $collection = $collection-&gt;db(Mango::Database-&gt;new);
</pre>
<p>Mango::Database object this collection belongs to.</p> <h3>name</h3>
<pre>  my $name    = $collection-&gt;name;
  $collection = $collection-&gt;name('bar');
</pre>
<p>Name of this collection.</p> <h2>METHODS</h2>
<p>Mango::Collection inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>aggregate</h3>
<pre>  my $cursor = $collection-&gt;aggregate(
    [{'$group' =&gt; {_id =&gt; undef, total =&gt; {'$sum' =&gt; '$foo'}}}]);
  my $collection = $collection-&gt;aggregate(
    [{'$match' =&gt; {'$gt' =&gt; 23}}, {'$out' =&gt; 'some_collection'}]);
  my $doc = $collection-&gt;aggregate(
    [{'$match' =&gt; {'$gt' =&gt; 23}}], {explain =&gt; bson_true});
</pre>
<p>Aggregate collection with aggregation framework, additional options will be passed along to the server verbatim. You can also append a callback to perform operation non-blocking.</p>

<pre>  my $pipeline = [{'$group' =&gt; {_id =&gt; undef, total =&gt; {'$sum' =&gt; '$foo'}}}];
  $collection-&gt;aggregate($pipeline =&gt; sub {
    my ($collection, $err, $cursor) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>build_index_name</h3>
<pre>  my $name = $collection-&gt;build_index_name(bson_doc(foo =&gt; 1, bar =&gt; -1));
  my $name = $collection-&gt;build_index_name({foo =&gt; 1});
</pre>
<p>Build name for index specification, the order of keys matters for compound indexes.</p> <h3>bulk</h3>
<pre>  my $bulk = $collection-&gt;bulk;
</pre>
<p>Build Mango::Bulk object.</p>

<pre>  my $bulk = $collection-&gt;bulk;
  $bulk-&gt;insert({foo =&gt; $_}) for 1 .. 10;
  $bulk-&gt;find({foo =&gt; 4})-&gt;update_one({'$set' =&gt; {bar =&gt; 'baz'}});
  $bulk-&gt;find({foo =&gt; 7})-&gt;remove_one;
  my $results = $bulk-&gt;execute;
</pre> <h3>create</h3>
<pre>  $collection-&gt;create;
  $collection-&gt;create({capped =&gt; bson_true, max =&gt; 5, size =&gt; 10000});
</pre>
<p>Create collection. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;create({capped =&gt; bson_true, max =&gt; 5, size =&gt; 10000} =&gt; sub {
    my ($collection, $err) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>drop</h3>
<pre>  $collection-&gt;drop;
</pre>
<p>Drop collection. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;drop(sub {
    my ($collection, $err) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>drop_index</h3>
<pre>  $collection-&gt;drop_index('foo');
</pre>
<p>Drop index. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;drop_index(foo =&gt; sub {
    my ($collection, $err) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>ensure_index</h3>
<pre>  $collection-&gt;ensure_index(bson_doc(foo =&gt; 1, bar =&gt; -1));
  $collection-&gt;ensure_index({foo =&gt; 1});
  $collection-&gt;ensure_index({foo =&gt; 1}, {unique =&gt; bson_true});
</pre>
<p>Make sure an index exists, the order of keys matters for compound indexes, additional options will be passed along to the server verbatim. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;ensure_index(({foo =&gt; 1}, {unique =&gt; bson_true}) =&gt; sub {
    my ($collection, $err) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>find</h3>
<pre>  my $cursor = $collection-&gt;find;
  my $cursor = $collection-&gt;find({foo =&gt; 'bar'});
  my $cursor = $collection-&gt;find({foo =&gt; 'bar'}, {foo =&gt; 1});
</pre>
<p>Build Mango::Cursor::Query object for query.</p>

<pre>  # Exclude &quot;_id&quot; field from results
  my $docs = $collection-&gt;find({foo =&gt; 'bar'}, {_id =&gt; 0})-&gt;all;
</pre> <h3>find_and_modify</h3>
<pre>  my $doc = $collection-&gt;find_and_modify(
    {query =&gt; {foo =&gt; 'bar'}, update =&gt; {'$set' =&gt; {foo =&gt; 'baz'}}});
</pre>
<p>Fetch and update or remove a document atomically. You can also append a callback to perform operation non-blocking.</p>

<pre>  my $opts = {query =&gt; {foo =&gt; 'bar'}, update =&gt; {'$set' =&gt; {foo =&gt; 'baz'}}};
  $collection-&gt;find_and_modify($opts =&gt; sub {
    my ($collection, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>By default this method returns the unmodified version of the document. To change this behaviour, add the option &quot;new =&gt; 1&quot;.</p> <h3>find_one</h3>
<pre>  my $doc = $collection-&gt;find_one({foo =&gt; 'bar'});
  my $doc = $collection-&gt;find_one({foo =&gt; 'bar'}, {foo =&gt; 1});
  my $doc = $collection-&gt;find_one($oid, {foo =&gt; 1});
</pre>
<p>Find one document. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;find_one({foo =&gt; 'bar'} =&gt; sub {
    my ($collection, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>full_name</h3>
<pre>  my $name = $collection-&gt;full_name;
</pre>
<p>Full name of this collection.</p> <h3>index_information</h3>
<pre>  my $info = $collection-&gt;index_information;
  # return only the 5 first indexes
  my $info = $collection-&gt;index_information(cursor =&gt; { batchSize =&gt; 5 });
</pre>
<p>Get index information for collection. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;index_information(sub {
    my ($collection, $err, $info) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>insert</h3>
<pre>  my $oid  = $collection-&gt;insert({foo =&gt; 'bar'});
  my $oids = $collection-&gt;insert([{foo =&gt; 'bar'}, {baz =&gt; 'yada'}]);
</pre>
<p>Insert one or more documents into collection. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;insert({foo =&gt; 'bar'} =&gt; sub {
    my ($collection, $err, $oid) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>Note that &quot;insert&quot; has to ensure each document has an &quot;_id&quot; before sending them to MongoDB. To avoid modifying your data, it makes a copy of the documents. This can be a bit slow if you are sending big objects like pictures. To avoid that, consider using &quot;save&quot; instead.</p> <h3>map_reduce</h3>
<pre>  my $collection = $collection-&gt;map_reduce($map, $reduce, {out =&gt; 'foo'});
  my $docs = $collection-&gt;map_reduce($map, $reduce, {out =&gt; {inline =&gt; 1}});
  my $docs = $collection-&gt;map_reduce(
    bson_code($map), bson_code($reduce), {out =&gt; {inline =&gt; 1}});
</pre>
<p>Perform map/reduce operation on collection, additional options will be passed along to the server verbatim. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;map_reduce(($map, $reduce, {out =&gt; {inline =&gt; 1}}) =&gt; sub {
      my ($collection, $err, $docs) = @_;
      ...
    }
  );
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>options</h3>
<pre>  my $doc = $collection-&gt;options;
</pre>
<p>Get options for collection. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;options(sub {
    my ($collection, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>remove</h3>
<pre>  my $result = $collection-&gt;remove;
  my $result = $collection-&gt;remove($oid);
  my $result = $collection-&gt;remove({foo =&gt; 'bar'});
  my $result = $collection-&gt;remove({foo =&gt; 'bar'}, {single =&gt; 1});
</pre>
<p>Remove documents from collection. You can also append a callback to perform operation non-blocking. Returns a WriteResult document.</p>

<pre>  $collection-&gt;remove(({foo =&gt; 'bar'}, {single =&gt; 1}) =&gt; sub {
    my ($collection, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>single</dt> 
<dd> <pre>  single =&gt; 1
    </pre> <p>Remove only one document.</p> </dd>
</dl> <h3>rename</h3>
<pre>  my $new_collection = $collection-&gt;rename('NewName');
</pre>
<p>Rename a collection, keeping all of its original contents and options. Returns a new Mango::Collection object pointing to the renamed collection. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;rename('NewName' =&gt; sub {
    my ($collection, $err, $oid) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>save</h3>
<pre>  my $oid = $collection-&gt;save({foo =&gt; 'bar'});
</pre>
<p>Save document to collection. The document MUST have an &quot;_id&quot;. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;save({foo =&gt; 'bar'} =&gt; sub {
    my ($collection, $err, $oid) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>stats</h3>
<pre>  my $stats = $collection-&gt;stats;
</pre>
<p>Get collection statistics. You can also append a callback to perform operation non-blocking.</p>

<pre>  $collection-&gt;stats(sub {
    my ($collection, $err, $stats) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>update</h3>
<pre>  my $result = $collection-&gt;update($oid, {foo =&gt; 'baz'});
  my $result = $collection-&gt;update({foo =&gt; 'bar'}, {foo =&gt; 'baz'});
  my $result = $collection-&gt;update({foo =&gt; 'bar'}, {foo =&gt; 'baz'}, {multi =&gt; 1});
</pre>
<p>Update document in collection. You can also append a callback to perform operation non-blocking. Returns a WriteResult document.</p>

<pre>  $collection-&gt;update(({foo =&gt; 'bar'}, {foo =&gt; 'baz'}, {multi =&gt; 1}) =&gt; sub {
    my ($collection, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre>
<p>These options are currently available:</p>
<dl> 
<dt>multi</dt> 
<dd> <pre>  multi =&gt; 1
    </pre> <p>Update more than one document.</p> </dd> 
<dt>upsert</dt> 
<dd> <pre>  upsert =&gt; 1
    </pre> <p>Insert document if none could be updated.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
