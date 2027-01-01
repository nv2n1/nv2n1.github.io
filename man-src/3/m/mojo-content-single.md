---
title: "Mojo::Content::Single(3)"
name: "mojo-content-single"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-content-single/"
description: "Mojo::Content::Single – HTTP content"
---

<p>Mojo::Content::Single – HTTP content</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Content::Single;
  my $single = Mojo::Content::Single-&gt;new;
  $single-&gt;parse("Content-Length: 12\x0d\x0a\x0d\x0aHello World!");
  say $single-&gt;headers-&gt;content_length;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Content::Single is a container for HTTP content, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt; and RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt;.</p> <h2>EVENTS</h2>
<p>Mojo::Content::Single inherits all events from Mojo::Content and can emit the following new ones.</p> <h3>upgrade</h3>
<pre>  $single-&gt;on(upgrade =&gt; sub ($single, $multi) {...});
</pre>
<p>Emitted when content gets upgraded to a Mojo::Content::MultiPart object.</p>

<pre>  $single-&gt;on(upgrade =&gt; sub ($single, $multi) {
    return unless $multi-&gt;headers-&gt;content_type =~ /multipart\/([^;]+)/i;
    say &quot;Multipart: $1&quot;;
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Content::Single inherits all attributes from Mojo::Content and implements the following new ones.</p> <h3>asset</h3>
<pre>  my $asset = $single-&gt;asset;
  $single   = $single-&gt;asset(Mojo::Asset::Memory-&gt;new);
</pre>
<p>The actual content, defaults to a Mojo::Asset::Memory object with &quot;auto_upgrade&quot; in Mojo::Asset::Memory enabled.</p> <h3>auto_upgrade</h3>
<pre>  my $bool = $single-&gt;auto_upgrade;
  $single  = $single-&gt;auto_upgrade($bool);
</pre>
<p>Try to detect multipart content and automatically upgrade to a Mojo::Content::MultiPart object, defaults to a true value.</p> <h2>METHODS</h2>
<p>Mojo::Content::Single inherits all methods from Mojo::Content and implements the following new ones.</p> <h3>body_contains</h3>
<pre>  my $bool = $single-&gt;body_contains('1234567');
</pre>
<p>Check if content contains a specific string.</p> <h3>body_size</h3>
<pre>  my $size = $single-&gt;body_size;
</pre>
<p>Content size in bytes.</p> <h3>clone</h3>
<pre>  my $clone = $single-&gt;clone;
</pre>
<p>Return a new Mojo::Content::Single object cloned from this content if possible, otherwise return &quot;undef&quot;.</p> <h3>get_body_chunk</h3>
<pre>  my $bytes = $single-&gt;get_body_chunk(0);
</pre>
<p>Get a chunk of content starting from a specific position. Note that it might not be possible to get the same chunk twice if content was generated dynamically.</p> <h3>new</h3>
<pre>  my $single = Mojo::Content::Single-&gt;new;
  my $single = Mojo::Content::Single-&gt;new(asset =&gt; Mojo::Asset::File-&gt;new);
  my $single = Mojo::Content::Single-&gt;new({asset =&gt; Mojo::Asset::File-&gt;new});
</pre>
<p>Construct a new Mojo::Content::Single object and subscribe to event &quot;read&quot; in Mojo::Content with default content parser.</p> <h3>parse</h3>
<pre>  $single = $single-&gt;parse(&quot;Content-Length: 12\x0d\x0a\x0d\x0aHello World!&quot;);
  my $multi = $single-&gt;parse(&quot;Content-Type: multipart/form-data\x0d\x0a\x0d\x0a&quot;);
</pre>
<p>Parse content chunk and upgrade to Mojo::Content::MultiPart object if necessary.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
