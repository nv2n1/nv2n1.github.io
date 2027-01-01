---
title: "Mojo::Asset::File(3)"
name: "mojo-asset-file"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-asset-file/"
description: "Mojo::Asset::File – File storage for HTTP content"
---

<p>Mojo::Asset::File – File storage for HTTP content</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Asset::File;
  # Temporary file
  my $file = Mojo::Asset::File-&gt;new;
  $file-&gt;add_chunk('foo bar baz');
  say 'File contains "bar"' if $file-&gt;contains('bar') &gt;= 0;
  say $file-&gt;slurp;
  # Existing file
  my $file = Mojo::Asset::File-&gt;new(path =&gt; '/home/sri/foo.txt');
  $file-&gt;move_to('/yada.txt');
  say $file-&gt;slurp;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Asset::File is a file storage backend for HTTP content.</p> <h2>EVENTS</h2>
<p>Mojo::Asset::File inherits all events from Mojo::Asset.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Asset::File inherits all attributes from Mojo::Asset and implements the following new ones.</p> <h3>cleanup</h3>
<pre>  my $bool = $file-&gt;cleanup;
  $file    = $file-&gt;cleanup($bool);
</pre>
<p>Delete &quot;path&quot; automatically once the file is not used anymore.</p> <h3>handle</h3>
<pre>  my $handle = $file-&gt;handle;
  $file      = $file-&gt;handle(IO::File-&gt;new);
</pre>
<p>Filehandle, created on demand for &quot;path&quot;, which can be generated automatically and safely based on &quot;tmpdir&quot;.</p> <h3>path</h3>
<pre>  my $path = $file-&gt;path;
  $file    = $file-&gt;path('/home/sri/foo.txt');
</pre>
<p>File path used to create &quot;handle&quot;.</p> <h3>tmpdir</h3>
<pre>  my $tmpdir = $file-&gt;tmpdir;
  $file      = $file-&gt;tmpdir('/tmp');
</pre>
<p>Temporary directory used to generate &quot;path&quot;, defaults to the value of the &quot;MOJO_TMPDIR&quot; environment variable or auto-detection.</p> <h2>METHODS</h2>
<p>Mojo::Asset::File inherits all methods from Mojo::Asset and implements the following new ones.</p> <h3>add_chunk</h3>
<pre>  $file = $file-&gt;add_chunk('foo bar baz');
</pre>
<p>Add chunk of data.</p> <h3>contains</h3>
<pre>  my $position = $file-&gt;contains('bar');
</pre>
<p>Check if asset contains a specific string.</p> <h3>get_chunk</h3>
<pre>  my $bytes = $file-&gt;get_chunk($offset);
  my $bytes = $file-&gt;get_chunk($offset, $max);
</pre>
<p>Get chunk of data starting from a specific position, defaults to a maximum chunk size of 131072 bytes (128KiB).</p> <h3>is_file</h3>
<pre>  my $bool = $file-&gt;is_file;
</pre>
<p>True, this is a Mojo::Asset::File object.</p> <h3>move_to</h3>
<pre>  $file = $file-&gt;move_to('/home/sri/bar.txt');
</pre>
<p>Move asset data into a specific file and disable &quot;cleanup&quot;.</p> <h3>mtime</h3>
<pre>  my $mtime = $file-&gt;mtime;
</pre>
<p>Modification time of asset.</p> <h3>new</h3>
<pre>  my $file = Mojo::Asset::File-&gt;new;
  my $file = Mojo::Asset::File-&gt;new(path =&gt; '/home/sri/test.txt');
  my $file = Mojo::Asset::File-&gt;new({path =&gt; '/home/sri/test.txt'});
</pre>
<p>Construct a new Mojo::Asset::File object.</p> <h3>size</h3>
<pre>  my $size = $file-&gt;size;
</pre>
<p>Size of asset data in bytes.</p> <h3>slurp</h3>
<pre>  my $bytes = $file-&gt;slurp;
</pre>
<p>Read all asset data at once.</p> <h3>to_file</h3>
<pre>  $file = $file-&gt;to_file;
</pre>
<p>Does nothing but return the invocant, since we already have a Mojo::Asset::File object.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
