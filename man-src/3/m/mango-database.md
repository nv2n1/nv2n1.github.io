---
title: "Mango::Database(3)"
name: "mango-database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-database/"
description: "Mango::Database – MongoDB database"
---

<p>Mango::Database – MongoDB database</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::Database;
  my $db = Mango::Database-&gt;new(mango =&gt; $mango);
  my $collection = $db-&gt;collection('foo');
  my $gridfs     = $db-&gt;gridfs;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::Database is a container for MongoDB databases used by Mango.</p> <h2>ATTRIBUTES</h2>
<p>Mango::Database implements the following attributes.</p> <h3>mango</h3>
<pre>  my $mango = $db-&gt;mango;
  $db       = $db-&gt;mango(Mango-&gt;new);
</pre>
<p>Mango object this database belongs to. Note that this reference is usually weakened, so the Mango object needs to be referenced elsewhere as well.</p> <h3>name</h3>
<pre>  my $name = $db-&gt;name;
  $db      = $db-&gt;name('bar');
</pre>
<p>Name of this database.</p> <h2>METHODS</h2>
<p>Mango::Database inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>build_write_concern</h3>
<pre>  my $concern = $db-&gt;build_write_concern;
</pre>
<p>Build write concern based on l&lt;/&quot;mango&quot;&gt; settings.</p> <h3>collection</h3>
<pre>  my $collection = $db-&gt;collection('foo');
</pre>
<p>Build Mango::Collection object for collection.</p> <h3>collection_names</h3>
<pre>  my $names = $db-&gt;collection_names;
</pre>
<p>Names of all collections in this database. You can filter the results by using the same arguments as for &quot;list_collections&quot;. You can also append a callback to perform operation non-blocking.</p>

<pre>  $db-&gt;collection_names(sub {
    my ($db, $err, $names) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>command</h3>
<pre>  my $doc = $db-&gt;command(bson_doc(text =&gt; 'foo.bar', search =&gt; 'test'));
  my $doc = $db-&gt;command(bson_doc(getLastError =&gt; 1, w =&gt; 2));
  my $doc = $db-&gt;command('getLastError', w =&gt; 2);
</pre>
<p>Run command against database. You can also append a callback to run command non-blocking.</p>

<pre>  $db-&gt;command(('getLastError', w =&gt; 2) =&gt; sub {
    my ($db, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>dereference</h3>
<pre>  my $doc = $db-&gt;dereference($dbref);
</pre>
<p>Resolve database reference. You can also append a callback to perform operation non-blocking.</p>

<pre>  $db-&gt;dereference($dbref =&gt; sub {
    my ($db, $err, $doc) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>gridfs</h3>
<pre>  my $gridfs = $db-&gt;gridfs;
</pre>
<p>Build Mango::GridFS object.</p> <h3>list_collections</h3>
<pre>  # return a cursor for all collections
  my $cursor = $db-&gt;list_collections;
  # only collections which name matchs a regex
  my $cursor = $db-&gt;list_collections(filter =&gt; { name =&gt; qr{^prefix} });
  # only capped collections
  my $cursor = $db-&gt;list_collections(filter =&gt; { 'options.capped' =&gt; 1 });
  # only the first 10 collections
  my $cursor = $db-&gt;list_collections(cursor =&gt; { batchSize =&gt; 10 });
</pre>
<p>Returns a Mango::Cursor of all collections in this database. Each collection is represented by a document containing at least the keys &quot;name&quot; and &quot;options&quot;. You can also append a callback to perform operation non-blocking.</p>

<pre>  $db-&gt;list_collections(sub {
    my ($db, $err, $cursor) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>stats</h3>
<pre>  my $stats = $db-&gt;stats;
</pre>
<p>Get database statistics. You can also append a callback to perform operation non-blocking.</p>

<pre>  $db-&gt;stats(sub {
    my ($db, $err, $stats) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
