---
title: "Plack::MIME(3)"
name: "plack-mime"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-mime/"
description: "Plack::MIME – MIME type registry"
---

<p>Plack::MIME – MIME type registry</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::MIME;
  my $mime = Plack::MIME-&gt;mime_type(".png"); # image/png
  # register new type(s)
  Plack::MIME-&gt;add_type(".foo" =&gt; "application/x-foo");
  # Use MIME::Types as a fallback
  use MIME::Types 'by_suffix';
  Plack::MIME-&gt;set_fallback(sub { (by_suffix $_[0])[0] });</code></pre><h2>DESCRIPTION</h2>
<p>Plack::MIME is a simple MIME type registry for Plack applications. The selection of MIME types is based on Rack's Rack::Mime module.</p> <h2>SEE ALSO</h2>
<p>Rack::Mime &lt;https://github.com/rack/rack/blob/master/lib/rack/mime.rb&gt; MIME::Types</p>
