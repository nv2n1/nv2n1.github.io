---
title: "Mango::GridFS(3)"
name: "mango-gridfs"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-gridfs/"
description: "Mango::GridFS – GridFS"
---

<p>Mango::GridFS – GridFS</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::GridFS;
  my $gridfs = Mango::GridFS-&gt;new(db =&gt; $db);
  my $reader = $gridfs-&gt;reader;
  my $writer = $gridfs-&gt;writer;</code></pre><h2>DESCRIPTION</h2>
<p>Mango::GridFS is an interface for MongoDB GridFS access.</p> <h2>ATTRIBUTES</h2>
<p>Mango::GridFS implements the following attributes.</p> <h3>chunks</h3>
<pre>  my $chunks = $gridfs-&gt;chunks;
  $gridfs    = $gridfs-&gt;chunks(Mango::Collection-&gt;new);
</pre>
<p>Mango::Collection object for &quot;chunks&quot; collection, defaults to one based on &quot;prefix&quot;.</p> <h3>db</h3>
<pre>  my $db  = $gridfs-&gt;db;
  $gridfs = $gridfs-&gt;db(Mango::Database-&gt;new);
</pre>
<p>Mango::Database object GridFS belongs to.</p> <h3>files</h3>
<pre>  my $files = $gridfs-&gt;files;
  $gridfs   = $gridfs-&gt;files(Mango::Collection-&gt;new);
</pre>
<p>Mango::Collection object for &quot;files&quot; collection, defaults to one based on &quot;prefix&quot;.</p> <h3>prefix</h3>
<pre>  my $prefix = $gridfs-&gt;prefix;
  $gridfs    = $gridfs-&gt;prefix('foo');
</pre>
<p>Prefix for GridFS collections, defaults to &quot;fs&quot;.</p> <h2>METHODS</h2>
<p>Mango::GridFS inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>delete</h3>
<pre>  $gridfs-&gt;delete($oid);
</pre>
<p>Delete file. You can also append a callback to perform operation non-blocking.</p>

<pre>  $gridfs-&gt;delete($oid =&gt; sub {
    my ($gridfs, $err) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>find_version</h3>
<pre>  my $oid = $gridfs-&gt;find_version('test.txt', 1);
</pre>
<p>Find versions of files, positive numbers from 0 and upwards always point to a specific version, negative ones start with &quot;-1&quot; for the most recently added version. You can also append a callback to perform operation non-blocking.</p>

<pre>  $gridfs-&gt;find_version(('test.txt', 1) =&gt; sub {
    my ($gridfs, $err, $oid) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>list</h3>
<pre>  my $names = $gridfs-&gt;list;
</pre>
<p>List files. You can also append a callback to perform operation non-blocking.</p>

<pre>  $gridfs-&gt;list(sub {
    my ($gridfs, $err, $names) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>reader</h3>
<pre>  my $reader = $gridfs-&gt;reader;
</pre>
<p>Build Mango::GridFS::Reader object.</p>

<pre>  # Read all data at once from newest version of file
  my $oid  = $gridfs-&gt;find_version('test.txt', -1);
  my $data = $gridfs-&gt;reader-&gt;open($oid)-&gt;slurp;
  # Read all data in chunks from file
  my $reader = $gridfs-&gt;reader-&gt;open($oid);
  while (defined(my $chunk = $reader-&gt;read)) { say &quot;Chunk: $chunk&quot; }
</pre> <h3>writer</h3>
<pre>  my $writer = $gridfs-&gt;writer;
</pre>
<p>Build Mango::GridFS::Writer object.</p>

<pre>  # Write all data at once to file with name
  my $oid = $gridfs-&gt;writer-&gt;filename('test.txt')-&gt;write('Hello!')-&gt;close;
  # Write data in chunks to file
  my $writer = $gridfs-&gt;writer;
  $writer-&gt;write($_) for 1 .. 100;
  my $oid = $writer-&gt;close;
</pre> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
