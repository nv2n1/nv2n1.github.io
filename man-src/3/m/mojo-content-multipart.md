---
title: "Mojo::Content::MultiPart(3)"
name: "mojo-content-multipart"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-content-multipart/"
description: "Mojo::Content::MultiPart – HTTP multipart content"
---

<p>Mojo::Content::MultiPart – HTTP multipart content</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Content::MultiPart;
  my $multi = Mojo::Content::MultiPart-&gt;new;
  $multi-&gt;parse('Content-Type: multipart/mixed; boundary=---foobar');
  my $single = $multi-&gt;parts-&gt;[4];</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Content::MultiPart is a container for HTTP multipart content, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt;, RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt; and RFC 2388 &lt;https://tools.ietf.org/html/rfc2388&gt;.</p> <h2>EVENTS</h2>
<p>Mojo::Content::MultiPart inherits all events from Mojo::Content and can emit the following new ones.</p> <h3>part</h3>
<pre>  $multi-&gt;on(part =&gt; sub ($multi, $single) {...});
</pre>
<p>Emitted when a new Mojo::Content::Single part starts.</p>

<pre>  $multi-&gt;on(part =&gt; sub ($multi, $single) {
    return unless $single-&gt;headers-&gt;content_disposition =~ /name=&quot;([^&quot;]+)&quot;/;
    say &quot;Field: $1&quot;;
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Content::MultiPart inherits all attributes from Mojo::Content and implements the following new ones.</p> <h3>parts</h3>
<pre>  my $parts = $multi-&gt;parts;
  $multi    = $multi-&gt;parts([Mojo::Content::Single-&gt;new]);
</pre>
<p>Content parts embedded in this multipart content, usually Mojo::Content::Single objects.</p> <h2>METHODS</h2>
<p>Mojo::Content::MultiPart inherits all methods from Mojo::Content and implements the following new ones.</p> <h3>body_contains</h3>
<pre>  my $bool = $multi-&gt;body_contains('foobarbaz');
</pre>
<p>Check if content parts contain a specific string.</p> <h3>body_size</h3>
<pre>  my $size = $multi-&gt;body_size;
</pre>
<p>Content size in bytes.</p> <h3>build_boundary</h3>
<pre>  my $boundary = $multi-&gt;build_boundary;
</pre>
<p>Generate a suitable boundary for content and add it to &quot;Content-Type&quot; header.</p> <h3>clone</h3>
<pre>  my $clone = $multi-&gt;clone;
</pre>
<p>Return a new Mojo::Content::MultiPart object cloned from this content if possible, otherwise return &quot;undef&quot;.</p> <h3>get_body_chunk</h3>
<pre>  my $bytes = $multi-&gt;get_body_chunk(0);
</pre>
<p>Get a chunk of content starting from a specific position. Note that it might not be possible to get the same chunk twice if content was generated dynamically.</p> <h3>is_multipart</h3>
<pre>  my $bool = $multi-&gt;is_multipart;
</pre>
<p>True, this is a Mojo::Content::MultiPart object.</p> <h3>new</h3>
<pre>  my $multi = Mojo::Content::MultiPart-&gt;new;
  my $multi
    = Mojo::Content::MultiPart-&gt;new(parts =&gt; [Mojo::Content::Single-&gt;new]);
  my $multi
    = Mojo::Content::MultiPart-&gt;new({parts =&gt; [Mojo::Content::Single-&gt;new]});
</pre>
<p>Construct a new Mojo::Content::MultiPart object and subscribe to event &quot;read&quot; in Mojo::Content with default content parser.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
