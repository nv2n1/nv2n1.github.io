---
title: "Mojolicious::Types(3)"
name: "mojolicious-types"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-types/"
description: "Mojolicious::Types – MIME types"
---

<p>Mojolicious::Types – MIME types</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Types;
  my $types = Mojolicious::Types-&gt;new;
  $types-&gt;type(foo =&gt; 'text/foo');
  say $types-&gt;type('foo');</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Types manages MIME types for Mojolicious.</p>

<pre>  appcache -&gt; text/cache-manifest
  atom     -&gt; application/atom+xml
  bin      -&gt; application/octet-stream
  css      -&gt; text/css
  gif      -&gt; image/gif
  gz       -&gt; application/x-gzip
  htm      -&gt; text/html
  html     -&gt; text/html;charset=UTF-8
  ico      -&gt; image/x-icon
  jpeg     -&gt; image/jpeg
  jpg      -&gt; image/jpeg
  js       -&gt; application/javascript
  json     -&gt; application/json;charset=UTF-8
  mp3      -&gt; audio/mpeg
  mp4      -&gt; video/mp4
  ogg      -&gt; audio/ogg
  ogv      -&gt; video/ogg
  pdf      -&gt; application/pdf
  png      -&gt; image/png
  rss      -&gt; application/rss+xml
  sse      -&gt; text/event-stream
  svg      -&gt; image/svg+xml
  ttf      -&gt; font/ttf
  txt      -&gt; text/plain;charset=UTF-8
  webm     -&gt; video/webm
  woff     -&gt; font/woff
  woff2    -&gt; font/woff2
  xml      -&gt; application/xml,text/xml
  zip      -&gt; application/zip
</pre>
<p>The most common ones are already defined.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Types implements the following attributes.</p> <h3>mapping</h3>
<pre>  my $mapping = $types-&gt;mapping;
  $types      = $types-&gt;mapping({png =&gt; ['image/png']});
</pre>
<p>MIME type mapping.</p> <h2>METHODS</h2>
<p>Mojolicious::Types inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>content_type</h3>
<pre>  $types-&gt;content_type(Mojolicious::Controller-&gt;new, {ext =&gt; 'json'});
</pre>
<p>Detect MIME type for Mojolicious::Controller object unless a &quot;Content-Type&quot; response header has already been set, defaults to using &quot;application/octet-stream&quot; if no better alternative could be found. These options are currently available:</p>
<dl> 
<dt>ext</dt> 
<dd> <pre>  ext =&gt; 'json'
    </pre> <p>File extension to get MIME type for.</p> </dd> 
<dt>file</dt> 
<dd> <pre>  file =&gt; 'foo/bar.png'
    </pre> <p>File path to get MIME type for.</p> </dd>
</dl> <h3>detect</h3>
<pre>  my $exts = $types-&gt;detect('text/html, application/json;q=9');
</pre>
<p>Detect file extensions from &quot;Accept&quot; header value.</p>

<pre>  # List detected extensions prioritized
  say for @{$types-&gt;detect('application/json, text/xml;q=0.1', 1)};
</pre> <h3>file_type</h3>
<pre>  my $type = $types-&gt;file_type('foo/bar.png');
</pre>
<p>Get MIME type for file path.</p> <h3>type</h3>
<pre>  my $type = $types-&gt;type('png');
  $types   = $types-&gt;type(png =&gt; 'image/png');
  $types   = $types-&gt;type(json =&gt; ['application/json', 'text/x-json']);
</pre>
<p>Get or set MIME types for file extension, alternatives are only used for detection.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
