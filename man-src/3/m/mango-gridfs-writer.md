---
title: "Mango::GridFS::Writer(3)"
name: "mango-gridfs-writer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mango-gridfs-writer/"
description: "Mango::GridFS::Writer – GridFS writer"
---

<p>Mango::GridFS::Writer – GridFS writer</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mango::GridFS::Writer;
  my $writer = Mango::GridFS::Writer-&gt;new(gridfs =&gt; $gridfs);</code></pre><h2>DESCRIPTION</h2>
<p>Mango::GridFS::Writer writes files to GridFS.</p> <h2>ATTRIBUTES</h2>
<p>Mango::GridFS::Writer implements the following attributes.</p> <h3>chunk_size</h3>
<pre>  my $size = $writer-&gt;chunk_size;
  $writer  = $writer-&gt;chunk_size(1024);
</pre>
<p>Chunk size in bytes, defaults to 261120 (255KB).</p> <h3>content_type</h3>
<pre>  my $type = $writer-&gt;content_type;
  $writer  = $writer-&gt;content_type('text/plain');
</pre>
<p>Content type of file.</p> <h3>filename</h3>
<pre>  my $name = $writer-&gt;filename;
  $writer  = $writer-&gt;filename('foo.txt');
</pre>
<p>Name of file.</p> <h3>gridfs</h3>
<pre>  my $gridfs = $writer-&gt;gridfs;
  $writer    = $writer-&gt;gridfs(Mango::GridFS-&gt;new);
</pre>
<p>Mango::GridFS object this writer belongs to.</p> <h3>metadata</h3>
<pre>  my $data = $writer-&gt;metadata;
  $writer  = $writer-&gt;metadata({foo =&gt; 'bar'});
</pre>
<p>Additional information.</p> <h2>METHODS</h2>
<p>Mango::GridFS::Writer inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>close</h3>
<pre>  my $oid = $writer-&gt;close;
</pre>
<p>Close file. You can also append a callback to perform operation non-blocking.</p>

<pre>  $writer-&gt;close(sub {
    my ($writer, $err, $oid) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h3>is_closed</h3>
<pre>  my $success = $writer-&gt;is_closed;
</pre>
<p>Check if file has been closed.</p> <h3>write</h3>
<pre>  $writer = $writer-&gt;write('hello world!');
</pre>
<p>Write chunk. You can also append a callback to perform operation non-blocking.</p>

<pre>  $writer-&gt;write('hello world!' =&gt; sub {
    my ($writer, $err) = @_;
    ...
  });
  Mojo::IOLoop-&gt;start unless Mojo::IOLoop-&gt;is_running;
</pre> <h2>SEE ALSO</h2>
<p>Mango, Mojolicious::Guides, &lt;http://mojolicio.us&gt;.</p>
