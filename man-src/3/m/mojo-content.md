---
title: "Mojo::Content(3)"
name: "mojo-content"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-content/"
description: "Mojo::Content – HTTP content base class"
---

<p>Mojo::Content – HTTP content base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Mojo::Content::MyContent;
  use Mojo::Base 'Mojo::Content';
  sub body_contains  {...}
  sub body_size      {...}
  sub get_body_chunk {...}</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Content is an abstract base class for HTTP content containers, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt; and RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt;, like Mojo::Content::MultiPart and Mojo::Content::Single.</p> <h2>EVENTS</h2>
<p>Mojo::Content inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>body</h3>
<pre>  $content-&gt;on(body =&gt; sub ($content) {...});
</pre>
<p>Emitted once all headers have been parsed and the body starts.</p>

<pre>  $content-&gt;on(body =&gt; sub ($content) {
    $content-&gt;auto_upgrade(0) if $content-&gt;headers-&gt;header('X-No-MultiPart');
  });
</pre> <h3>drain</h3>
<pre>  $content-&gt;on(drain =&gt; sub ($content, $offset) {...});
</pre>
<p>Emitted once all data has been written.</p>

<pre>  $content-&gt;on(drain =&gt; sub ($content) {
    $content-&gt;write_chunk(time);
  });
</pre> <h3>read</h3>
<pre>  $content-&gt;on(read =&gt; sub ($content, $bytes) {...});
</pre>
<p>Emitted when a new chunk of content arrives.</p>

<pre>  $content-&gt;on(read =&gt; sub ($content, $bytes) {
    say &quot;Streaming: $bytes&quot;;
  });
</pre> <h3>sse</h3>
<pre>  $content-&gt;on(sse =&gt; sub ($content, $event) {...});
</pre>
<p>Emitted when a new Server-Sent Event (SSE) connection has been established and for each new event that arrives. Note that this event is <b>EXPERIMENTAL</b> and may change without warning!</p>

<pre>  $content-&gt;on(sse =&gt; sub ($content, $event) {
    if ($event) { say &quot;Type: $event-&gt;{type}, Data: $event-&gt;{data}&quot; }
    else        { say &quot;SSE connection established&quot; }
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Content implements the following attributes.</p> <h3>auto_decompress</h3>
<pre>  my $bool = $content-&gt;auto_decompress;
  $content = $content-&gt;auto_decompress($bool);
</pre>
<p>Decompress content automatically if &quot;is_compressed&quot; is true.</p> <h3>auto_relax</h3>
<pre>  my $bool = $content-&gt;auto_relax;
  $content = $content-&gt;auto_relax($bool);
</pre>
<p>Try to detect when relaxed parsing is necessary.</p> <h3>headers</h3>
<pre>  my $headers = $content-&gt;headers;
  $content    = $content-&gt;headers(Mojo::Headers-&gt;new);
</pre>
<p>Content headers, defaults to a Mojo::Headers object.</p> <h3>max_buffer_size</h3>
<pre>  my $size = $content-&gt;max_buffer_size;
  $content = $content-&gt;max_buffer_size(1024);
</pre>
<p>Maximum size in bytes of buffer for content parser, defaults to the value of the &quot;MOJO_MAX_BUFFER_SIZE&quot; environment variable or 262144 (256KiB).</p> <h3>max_leftover_size</h3>
<pre>  my $size = $content-&gt;max_leftover_size;
  $content = $content-&gt;max_leftover_size(1024);
</pre>
<p>Maximum size in bytes of buffer for pipelined HTTP requests, defaults to the value of the &quot;MOJO_MAX_LEFTOVER_SIZE&quot; environment variable or 262144 (256KiB).</p> <h3>relaxed</h3>
<pre>  my $bool = $content-&gt;relaxed;
  $content = $content-&gt;relaxed($bool);
</pre>
<p>Activate relaxed parsing for responses that are terminated with a connection close.</p> <h3>skip_body</h3>
<pre>  my $bool = $content-&gt;skip_body;
  $content = $content-&gt;skip_body($bool);
</pre>
<p>Skip body parsing and finish after headers.</p> <h2>METHODS</h2>
<p>Mojo::Content inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>body_contains</h3>
<pre>  my $bool = $content-&gt;body_contains('foo bar baz');
</pre>
<p>Check if content contains a specific string. Meant to be overloaded in a subclass.</p> <h3>body_size</h3>
<pre>  my $size = $content-&gt;body_size;
</pre>
<p>Content size in bytes. Meant to be overloaded in a subclass.</p> <h3>boundary</h3>
<pre>  my $boundary = $content-&gt;boundary;
</pre>
<p>Extract multipart boundary from &quot;Content-Type&quot; header.</p> <h3>charset</h3>
<pre>  my $charset = $content-&gt;charset;
</pre>
<p>Extract charset from &quot;Content-Type&quot; header.</p> <h3>clone</h3>
<pre>  my $clone = $content-&gt;clone;
</pre>
<p>Return a new Mojo::Content object cloned from this content if possible, otherwise return &quot;undef&quot;.</p> <h3>generate_body_chunk</h3>
<pre>  my $bytes = $content-&gt;generate_body_chunk(0);
</pre>
<p>Generate dynamic content.</p> <h3>get_body_chunk</h3>
<pre>  my $bytes = $content-&gt;get_body_chunk(0);
</pre>
<p>Get a chunk of content starting from a specific position. Meant to be overloaded in a subclass.</p> <h3>get_header_chunk</h3>
<pre>  my $bytes = $content-&gt;get_header_chunk(13);
</pre>
<p>Get a chunk of the headers starting from a specific position. Note that this method finalizes the content.</p> <h3>header_size</h3>
<pre>  my $size = $content-&gt;header_size;
</pre>
<p>Size of headers in bytes. Note that this method finalizes the content.</p> <h3>headers_contain</h3>
<pre>  my $bool = $content-&gt;headers_contain('foo bar baz');
</pre>
<p>Check if headers contain a specific string. Note that this method finalizes the content.</p> <h3>is_chunked</h3>
<pre>  my $bool = $content-&gt;is_chunked;
</pre>
<p>Check if &quot;Transfer-Encoding&quot; header indicates chunked transfer encoding.</p> <h3>is_compressed</h3>
<pre>  my $bool = $content-&gt;is_compressed;
</pre>
<p>Check &quot;Content-Encoding&quot; header for &quot;gzip&quot; value.</p> <h3>is_dynamic</h3>
<pre>  my $bool = $content-&gt;is_dynamic;
</pre>
<p>Check if content will be dynamically generated, which prevents &quot;clone&quot; from working.</p> <h3>is_finished</h3>
<pre>  my $bool = $content-&gt;is_finished;
</pre>
<p>Check if parser is finished.</p> <h3>is_limit_exceeded</h3>
<pre>  my $bool = $content-&gt;is_limit_exceeded;
</pre>
<p>Check if buffer has exceeded &quot;max_buffer_size&quot;.</p> <h3>is_multipart</h3>
<pre>  my $bool = $content-&gt;is_multipart;
</pre>
<p>False, this is not a Mojo::Content::MultiPart object.</p> <h3>is_parsing_body</h3>
<pre>  my $bool = $content-&gt;is_parsing_body;
</pre>
<p>Check if body parsing started yet.</p> <h3>is_sse</h3>
<pre>  my $bool = $content-&gt;is_sse;
</pre>
<p>Check if &quot;Content-Type&quot; header indicates Server-Sent Events (SSE). Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h3>leftovers</h3>
<pre>  my $bytes = $content-&gt;leftovers;
</pre>
<p>Get leftover data from content parser.</p> <h3>parse</h3>
<pre>  $content
    = $content-&gt;parse(&quot;Content-Length: 12\x0d\x0a\x0d\x0aHello World!&quot;);
</pre>
<p>Parse content chunk.</p> <h3>parse_body</h3>
<pre>  $content = $content-&gt;parse_body('Hi!');
</pre>
<p>Parse body chunk and skip headers.</p> <h3>progress</h3>
<pre>  my $size = $content-&gt;progress;
</pre>
<p>Size of content already received from message in bytes.</p> <h3>write</h3>
<pre>  $content = $content-&gt;write;
  $content = $content-&gt;write('');
  $content = $content-&gt;write($bytes);
  $content = $content-&gt;write($bytes =&gt; sub {...});
</pre>
<p>Write dynamic content non-blocking, the optional drain callback will be executed once all data has been written. Calling this method without a chunk of data will finalize the &quot;headers&quot; and allow for dynamic content to be written later. You can write an empty chunk of data at any time to end the stream.</p>

<pre>  # Make sure previous chunk of data has been written before continuing
  $content-&gt;write('He' =&gt; sub ($content) {
    $content-&gt;write('llo!' =&gt; sub ($content) {
      $content-&gt;write('');
    });
  });
</pre> <h3>write_chunk</h3>
<pre>  $content = $content-&gt;write_chunk;
  $content = $content-&gt;write_chunk('');
  $content = $content-&gt;write_chunk($bytes);
  $content = $content-&gt;write_chunk($bytes =&gt; sub {...});
</pre>
<p>Write dynamic content non-blocking with chunked transfer encoding, the optional drain callback will be executed once all data has been written. Calling this method without a chunk of data will finalize the &quot;headers&quot; and allow for dynamic content to be written later. You can write an empty chunk of data at any time to end the stream.</p>

<pre>  # Make sure previous chunk of data has been written before continuing
  $content-&gt;write_chunk('He' =&gt; sub ($content) {
    $content-&gt;write_chunk('llo!' =&gt; sub ($content) {
      $content-&gt;write_chunk('');
    });
  });
</pre> <h3>write_sse</h3>
<pre>  $content = $content-&gt;write_sse;
  $content = $content-&gt;write_sse($event);
  $content = $content-&gt;write_sse($event =&gt; sub {...});
</pre>
<p>Write Server-Sent Event (SSE) non-blocking, the optional drain callback will be executed once all data has been written. Calling this method without an event will finalize the response headers and allow for events to be written later. Note that this method is <b>EXPERIMENTAL</b> and may change without warning!</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
