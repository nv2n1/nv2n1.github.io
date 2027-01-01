---
title: "Mojo::Upload(3)"
name: "mojo-upload"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-upload/"
description: "Mojo::Upload – Upload"
---

<p>Mojo::Upload – Upload</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Upload;
  my $upload = Mojo::Upload-&gt;new;
  say $upload-&gt;filename;
  $upload-&gt;move_to('/home/sri/foo.txt');</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Upload is a container for uploaded files.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Upload implements the following attributes.</p> <h3>asset</h3>
<pre>  my $asset = $upload-&gt;asset;
  $upload   = $upload-&gt;asset(Mojo::Asset::File-&gt;new);
</pre>
<p>Asset containing the uploaded data, usually a Mojo::Asset::File or Mojo::Asset::Memory object.</p> <h3>filename</h3>
<pre>  my $filename = $upload-&gt;filename;
  $upload      = $upload-&gt;filename('foo.txt');
</pre>
<p>Name of the uploaded file.</p> <h3>headers</h3>
<pre>  my $headers = $upload-&gt;headers;
  $upload     = $upload-&gt;headers(Mojo::Headers-&gt;new);
</pre>
<p>Headers for upload, usually a Mojo::Headers object.</p> <h3>name</h3>
<pre>  my $name = $upload-&gt;name;
  $upload  = $upload-&gt;name('foo');
</pre>
<p>Name of the upload.</p> <h2>METHODS</h2>
<p>Mojo::Upload inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>move_to</h3>
<pre>  $upload = $upload-&gt;move_to('/home/sri/foo.txt');
</pre>
<p>Move uploaded data into a specific file.</p> <h3>size</h3>
<pre>  my $size = $upload-&gt;size;
</pre>
<p>Size of uploaded data in bytes.</p> <h3>slurp</h3>
<pre>  my $bytes = $upload-&gt;slurp;
</pre>
<p>Read all uploaded data at once.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
