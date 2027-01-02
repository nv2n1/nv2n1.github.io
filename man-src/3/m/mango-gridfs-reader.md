---
title: "Mango::GridFS::Reader(3)"
name: "mango-gridfs-reader"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-gridfs-reader/"
description: "Mango::GridFS::Reader – GridFS reader"
---

<p>Mango::GridFS::Reader – GridFS reader</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::GridFS::Reader;
  my $reader = Mango::GridFS::Reader-&gt;new(gridfs =&gt; $gridfs);</code></pre><h2>DESCRIPTION</h2>
<p>Mango::GridFS::Reader reads files from GridFS.</p> <h2>ATTRIBUTES</h2>
<p>Mango::GridFS::Reader implements the following attributes.</p> <h3>gridfs</h3>
<pre>  my $gridfs = $reader-&gt;gridfs;
  $reader    = $reader-&gt;gridfs(Mango::GridFS-&gt;new);
</pre>
<p>Mango::GridFS object this reader belongs to.</p> <h2>METHODS</h2>
<p>Mango::GridFS::Reader inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>chunk_size</h3>
<pre>  my $size = $reader-&gt;chunk_size;
</pre>
<p>Chunk size in bytes.</p> <h3>content_type</h3>
<pre>  my $type = $reader-&gt;content_type;
</pre>
<p>Content type of file.</p> <h3>filename</h3>
<pre>  my $name = $reader-&gt;filename;
</pre>
<p>Name of file.</p> <h3>md5</h3>
<pre>  my $checksum = $reader-&gt;md5;
</pre>
<p>MD5 checksum for file.</p> <h3>metadata</h3>
<pre>  my $data = $reader-&gt;metadata;
</pre>
<p>Additional information.</p> <h3>open</h3>
<pre>  $reader = $reader-&gt;open($oid);
</pre>
<p>Open file. You can also append a callback to perform operation non-blocking.</p>

<pre>  $reader-&gt;open($oid =&gt; sub {
    my ($reader, $err) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>read</h3>
<pre>  my $chunk = $reader-&gt;read;
</pre>
<p>Read chunk. You can also append a callback to perform operation non-blocking.</p>

<pre>  $reader-&gt;read(sub {
    my ($reader, $err, $chunk) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>seek</h3>
<pre>  $reader = $reader-&gt;seek(13);
</pre>
<p>Change current position.</p> <h3>size</h3>
<pre>  my $size = $reader-&gt;size;
</pre>
<p>Size of entire file in bytes.</p> <h3>slurp</h3>
<pre>  my $data = $reader-&gt;slurp;
</pre>
<p>Slurp all remaining data from file. You can also append a callback to perform operation non-blocking.</p>

<pre>  $reader-&gt;slurp(sub {
    my ($reader, $err, $data) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>tell</h3>
<pre>  my $pos = $reader-&gt;tell;
</pre>
<p>Current position.</p> <h3>upload_date</h3>
<pre>  my $time = $reader-&gt;upload_date;
</pre>
<p>Date file was uploaded.</p> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
