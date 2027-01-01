---
title: "Mojo::Asset(3)"
name: "mojo-asset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-asset/"
description: "Mojo::Asset – HTTP content storage base class"
---

<p>Mojo::Asset – HTTP content storage base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Mojo::Asset::MyAsset;
  use Mojo::Base 'Mojo::Asset';
  sub add_chunk {...}
  sub contains  {...}
  sub get_chunk {...}
  sub move_to   {...}
  sub mtime     {...}
  sub size      {...}
  sub slurp     {...}
  sub to_file   {...}</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Asset is an abstract base class for HTTP content storage backends, like Mojo::Asset::File and Mojo::Asset::Memory.</p> <h2>EVENTS</h2>
<p>Mojo::Asset inherits all events from Mojo::EventEmitter.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Asset implements the following attributes.</p> <h3>end_range</h3>
<pre>  my $end = $asset-&gt;end_range;
  $asset  = $asset-&gt;end_range(8);
</pre>
<p>Pretend file ends earlier.</p> <h3>start_range</h3>
<pre>  my $start = $asset-&gt;start_range;
  $asset    = $asset-&gt;start_range(3);
</pre>
<p>Pretend file starts later.</p> <h2>METHODS</h2>
<p>Mojo::Asset inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>add_chunk</h3>
<pre>  $asset = $asset-&gt;add_chunk('foo bar baz');
</pre>
<p>Add chunk of data to asset. Meant to be overloaded in a subclass.</p> <h3>contains</h3>
<pre>  my $position = $asset-&gt;contains('bar');
</pre>
<p>Check if asset contains a specific string. Meant to be overloaded in a subclass.</p> <h3>get_chunk</h3>
<pre>  my $bytes = $asset-&gt;get_chunk($offset);
  my $bytes = $asset-&gt;get_chunk($offset, $max);
</pre>
<p>Get chunk of data starting from a specific position, defaults to a maximum chunk size of 131072 bytes (128KiB). Meant to be overloaded in a subclass.</p> <h3>is_file</h3>
<pre>  my $bool = $asset-&gt;is_file;
</pre>
<p>False, this is not a Mojo::Asset::File object.</p> <h3>is_range</h3>
<pre>  my $bool = $asset-&gt;is_range;
</pre>
<p>Check if asset has a &quot;start_range&quot; or &quot;end_range&quot;.</p> <h3>move_to</h3>
<pre>  $asset = $asset-&gt;move_to('/home/sri/foo.txt');
</pre>
<p>Move asset data into a specific file. Meant to be overloaded in a subclass.</p> <h3>mtime</h3>
<pre>  my $mtime = $asset-&gt;mtime;
</pre>
<p>Modification time of asset. Meant to be overloaded in a subclass.</p> <h3>size</h3>
<pre>  my $size = $asset-&gt;size;
</pre>
<p>Size of asset data in bytes. Meant to be overloaded in a subclass.</p> <h3>slurp</h3>
<pre>  my $bytes = $asset-&gt;slurp;
</pre>
<p>Read all asset data at once. Meant to be overloaded in a subclass.</p> <h3>to_file</h3>
<pre>  my $file = $asset-&gt;to_file;
</pre>
<p>Convert asset to Mojo::Asset::File object. Meant to be overloaded in a subclass.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
