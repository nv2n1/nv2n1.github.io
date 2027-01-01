---
title: "Mojo::Asset::Memory(3)"
name: "mojo-asset-memory"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-asset-memory/"
description: "Mojo::Asset::Memory – In-memory storage for HTTP content"
---

<p>Mojo::Asset::Memory – In-memory storage for HTTP content</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Asset::Memory;
  my $mem = Mojo::Asset::Memory-&gt;new;
  $mem-&gt;add_chunk('foo bar baz');
  say $mem-&gt;slurp;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Asset::Memory is an in-memory storage backend for HTTP content.</p> <h2>EVENTS</h2>
<p>Mojo::Asset::Memory inherits all events from Mojo::Asset and can emit the following new ones.</p> <h3>upgrade</h3>
<pre>  $mem-&gt;on(upgrade =&gt; sub ($mem, $file) {...});
</pre>
<p>Emitted when asset gets upgraded to a Mojo::Asset::File object.</p>

<pre>  $mem-&gt;on(upgrade =&gt; sub ($mem, $file) { $file-&gt;tmpdir('/tmp') });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Asset::Memory inherits all attributes from Mojo::Asset and implements the following new ones.</p> <h3>auto_upgrade</h3>
<pre>  my $bool = $mem-&gt;auto_upgrade;
  $mem     = $mem-&gt;auto_upgrade($bool);
</pre>
<p>Try to detect if content size exceeds &quot;max_memory_size&quot; limit and automatically upgrade to a Mojo::Asset::File object.</p> <h3>max_memory_size</h3>
<pre>  my $size = $mem-&gt;max_memory_size;
  $mem     = $mem-&gt;max_memory_size(1024);
</pre>
<p>Maximum size in bytes of data to keep in memory before automatically upgrading to a Mojo::Asset::File object, defaults to the value of the &quot;MOJO_MAX_MEMORY_SIZE&quot; environment variable or 262144 (256KiB).</p> <h3>mtime</h3>
<pre>  my $mtime = $mem-&gt;mtime;
  $mem      = $mem-&gt;mtime(1408567500);
</pre>
<p>Modification time of asset, defaults to the value of $^T.</p> <h2>METHODS</h2>
<p>Mojo::Asset::Memory inherits all methods from Mojo::Asset and implements the following new ones.</p> <h3>add_chunk</h3>
<pre>  $mem     = $mem-&gt;add_chunk('foo bar baz');
  my $file = $mem-&gt;add_chunk('abc' x 262144);
</pre>
<p>Add chunk of data and upgrade to Mojo::Asset::File object if necessary.</p> <h3>contains</h3>
<pre>  my $position = $mem-&gt;contains('bar');
</pre>
<p>Check if asset contains a specific string.</p> <h3>get_chunk</h3>
<pre>  my $bytes = $mem-&gt;get_chunk($offset);
  my $bytes = $mem-&gt;get_chunk($offset, $max);
</pre>
<p>Get chunk of data starting from a specific position, defaults to a maximum chunk size of 131072 bytes (128KiB).</p> <h3>move_to</h3>
<pre>  $mem = $mem-&gt;move_to('/home/sri/foo.txt');
</pre>
<p>Move asset data into a specific file.</p> <h3>size</h3>
<pre>  my $size = $mem-&gt;size;
</pre>
<p>Size of asset data in bytes.</p> <h3>slurp</h3>
<pre>  my $bytes = $mem-&gt;slurp;
</pre>
<p>Read all asset data at once.</p> <h3>to_file</h3>
<pre>  my $file = $mem-&gt;to_file;
</pre>
<p>Convert asset to Mojo::Asset::File object.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
