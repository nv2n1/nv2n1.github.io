---
title: "Mojo::Message(3)"
name: "mojo-message"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-message/"
description: "Mojo::Message – HTTP message base class"
---

<p>Mojo::Message – HTTP message base class</p> <h2>SYNOPSIS</h2>
<pre><code>  package Mojo::Message::MyMessage;
  use Mojo::Base 'Mojo::Message';
  sub cookies              {...}
  sub extract_start_line   {...}
  sub get_start_line_chunk {...}
  sub start_line_size      {...}</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Message is an abstract base class for HTTP message containers, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt;, RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt; and RFC 2388 &lt;https://tools.ietf.org/html/rfc2388&gt;, like Mojo::Message::Request and Mojo::Message::Response.</p> <h2>EVENTS</h2>
<p>Mojo::Message inherits all events from Mojo::EventEmitter and can emit the following new ones.</p> <h3>finish</h3>
<pre>  $msg-&gt;on(finish =&gt; sub ($msg) {...});
</pre>
<p>Emitted after message building or parsing is finished.</p>

<pre>  my $before = time;
  $msg-&gt;on(finish =&gt; sub ($msg) { $msg-&gt;headers-&gt;header('X-Parser-Time' =&gt; time - $before) });
</pre> <h3>progress</h3>
<pre>  $msg-&gt;on(progress =&gt; sub ($msg) {...});
</pre>
<p>Emitted when message building or parsing makes progress.</p>

<pre>  # Building
  $msg-&gt;on(progress =&gt; sub ($msg, $state, $offset) { say qq{Building &quot;$state&quot; at offset $offset} });
  # Parsing
  $msg-&gt;on(progress =&gt; sub ($msg) {
    return unless my $len = $msg-&gt;headers-&gt;content_length;
    my $size = $msg-&gt;content-&gt;progress;
    say 'Progress: ', $size == $len ? 100 : int($size / ($len / 100)), '%';
  });
</pre> <h2>ATTRIBUTES</h2>
<p>Mojo::Message implements the following attributes.</p> <h3>content</h3>
<pre>  my $msg = $msg-&gt;content;
  $msg    = $msg-&gt;content(Mojo::Content::Single-&gt;new);
</pre>
<p>Message content, defaults to a Mojo::Content::Single object.</p> <h3>default_charset</h3>
<pre>  my $charset = $msg-&gt;default_charset;
  $msg        = $msg-&gt;default_charset('UTF-8');
</pre>
<p>Default charset used by &quot;text&quot; and to extract data from &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; message body, defaults to &quot;UTF-8&quot;.</p> <h3>max_line_size</h3>
<pre>  my $size = $msg-&gt;max_line_size;
  $msg     = $msg-&gt;max_line_size(1024);
</pre>
<p>Maximum start-line size in bytes, defaults to the value of the &quot;MOJO_MAX_LINE_SIZE&quot; environment variable or 8192 (8KiB).</p> <h3>max_message_size</h3>
<pre>  my $size = $msg-&gt;max_message_size;
  $msg     = $msg-&gt;max_message_size(1024);
</pre>
<p>Maximum message size in bytes, defaults to the value of the &quot;MOJO_MAX_MESSAGE_SIZE&quot; environment variable or 16777216 (16MiB). Setting the value to 0 will allow messages of indefinite size.</p> <h3>version</h3>
<pre>  my $version = $msg-&gt;version;
  $msg        = $msg-&gt;version('1.1');
</pre>
<p>HTTP version of message, defaults to 1.1.</p> <h2>METHODS</h2>
<p>Mojo::Message inherits all methods from Mojo::EventEmitter and implements the following new ones.</p> <h3>body</h3>
<pre>  my $bytes = $msg-&gt;body;
  $msg      = $msg-&gt;body('Hello!');
</pre>
<p>Slurp or replace &quot;content&quot;.</p> <h3>body_params</h3>
<pre>  my $params = $msg-&gt;body_params;
</pre>
<p>&quot;POST&quot; parameters extracted from &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; message body, usually a Mojo::Parameters object. Note that this method caches all data, so it should not be called before the entire message body has been received. Parts of the message body need to be loaded into memory to parse &quot;POST&quot; parameters, so you have to make sure it is not excessively large. There's a 16MiB limit for requests and a 2GiB limit for responses by default.</p>

<pre>  # Get POST parameter names and values
  my $hash = $msg-&gt;body_params-&gt;to_hash;
</pre> <h3>body_size</h3>
<pre>  my $size = $msg-&gt;body_size;
</pre>
<p>Content size in bytes.</p> <h3>build_body</h3>
<pre>  my $bytes = $msg-&gt;build_body;
</pre>
<p>Render whole body with &quot;get_body_chunk&quot;.</p> <h3>build_headers</h3>
<pre>  my $bytes = $msg-&gt;build_headers;
</pre>
<p>Render all headers with &quot;get_header_chunk&quot;.</p> <h3>build_start_line</h3>
<pre>  my $bytes = $msg-&gt;build_start_line;
</pre>
<p>Render start-line with &quot;get_start_line_chunk&quot;.</p> <h3>cookie</h3>
<pre>  my $cookie = $msg-&gt;cookie('foo');
</pre>
<p>Access message cookies, usually Mojo::Cookie::Request or Mojo::Cookie::Response objects. If there are multiple cookies sharing the same name, and you want to access more than just the last one, you can use &quot;every_cookie&quot;. Note that this method caches all data, so it should not be called before all headers have been received.</p>

<pre>  # Get cookie value
  say $msg-&gt;cookie('foo')-&gt;value;
</pre> <h3>cookies</h3>
<pre>  my $cookies = $msg-&gt;cookies;
</pre>
<p>Access message cookies. Meant to be overloaded in a subclass.</p> <h3>dom</h3>
<pre>  my $dom        = $msg-&gt;dom;
  my $collection = $msg-&gt;dom('a[href]');
</pre>
<p>Retrieve message body from &quot;text&quot; and turn it into a Mojo::DOM object, an optional selector can be used to call the method &quot;find&quot; in Mojo::DOM on it right away, which then returns a Mojo::Collection object. Note that this method caches all data, so it should not be called before the entire message body has been received. The whole message body needs to be loaded into memory to parse it, so you have to make sure it is not excessively large. There's a 16MiB limit for requests and a 2GiB limit for responses by default.</p>

<pre>  # Perform &quot;find&quot; right away
  say $msg-&gt;dom('h1, h2, h3')-&gt;map('text')-&gt;join(&quot;\n&quot;);
  # Use everything else Mojo::DOM has to offer
  say $msg-&gt;dom-&gt;at('title')-&gt;text;
  say $msg-&gt;dom-&gt;at('body')-&gt;children-&gt;map('tag')-&gt;uniq-&gt;join(&quot;\n&quot;);
</pre> <h3>error</h3>
<pre>  my $err = $msg-&gt;error;
  $msg    = $msg-&gt;error({message =&gt; 'Parser error'});
</pre>
<p>Get or set message error, an &quot;undef&quot; return value indicates that there is no error.</p>

<pre>  # Connection or parser error
  $msg-&gt;error({message =&gt; 'Connection refused'});
  # 4xx/5xx response
  $msg-&gt;error({message =&gt; 'Internal Server Error', code =&gt; 500});
</pre> <h3>every_cookie</h3>
<pre>  my $cookies = $msg-&gt;every_cookie('foo');
</pre>
<p>Similar to &quot;cookie&quot;, but returns all message cookies sharing the same name as an array reference.</p>

<pre>  # Get first cookie value
  say $msg-&gt;every_cookie('foo')-&gt;[0]-&gt;value;
</pre> <h3>every_upload</h3>
<pre>  my $uploads = $msg-&gt;every_upload('foo');
</pre>
<p>Similar to &quot;upload&quot;, but returns all file uploads sharing the same name as an array reference.</p>

<pre>  # Get content of first uploaded file
  say $msg-&gt;every_upload('foo')-&gt;[0]-&gt;asset-&gt;slurp;
</pre> <h3>extract_start_line</h3>
<pre>  my $bool = $msg-&gt;extract_start_line(\$str);
</pre>
<p>Extract start-line from string. Meant to be overloaded in a subclass.</p> <h3>finish</h3>
<pre>  $msg = $msg-&gt;finish;
</pre>
<p>Finish message parser/generator.</p> <h3>fix_headers</h3>
<pre>  $msg = $msg-&gt;fix_headers;
</pre>
<p>Make sure message has all required headers.</p> <h3>get_body_chunk</h3>
<pre>  my $bytes = $msg-&gt;get_body_chunk($offset);
</pre>
<p>Get a chunk of body data starting from a specific position. Note that it might not be possible to get the same chunk twice if content was generated dynamically.</p> <h3>get_header_chunk</h3>
<pre>  my $bytes = $msg-&gt;get_header_chunk($offset);
</pre>
<p>Get a chunk of header data, starting from a specific position. Note that this method finalizes the message.</p> <h3>get_start_line_chunk</h3>
<pre>  my $bytes = $msg-&gt;get_start_line_chunk($offset);
</pre>
<p>Get a chunk of start-line data starting from a specific position. Meant to be overloaded in a subclass.</p> <h3>header_size</h3>
<pre>  my $size = $msg-&gt;header_size;
</pre>
<p>Size of headers in bytes. Note that this method finalizes the message.</p> <h3>headers</h3>
<pre>  my $headers = $msg-&gt;headers;
</pre>
<p>Message headers, usually a Mojo::Headers object.</p>

<pre>  # Longer version
  my $headers = $msg-&gt;content-&gt;headers;
</pre> <h3>is_finished</h3>
<pre>  my $bool = $msg-&gt;is_finished;
</pre>
<p>Check if message parser/generator is finished.</p> <h3>is_limit_exceeded</h3>
<pre>  my $bool = $msg-&gt;is_limit_exceeded;
</pre>
<p>Check if message has exceeded &quot;max_line_size&quot;, &quot;max_message_size&quot;, &quot;max_buffer_size&quot; in Mojo::Content or &quot;max_line_size&quot; in Mojo::Headers.</p> <h3>json</h3>
<pre>  my $value = $msg-&gt;json;
  my $value = $msg-&gt;json('/foo/bar');
</pre>
<p>Decode JSON message body directly using Mojo::JSON if possible, an &quot;undef&quot; return value indicates a bare &quot;null&quot; or that decoding failed. An optional JSON Pointer can be used to extract a specific value with Mojo::JSON::Pointer. Note that this method caches all data, so it should not be called before the entire message body has been received. The whole message body needs to be loaded into memory to parse it, so you have to make sure it is not excessively large. There's a 16MiB limit for requests and a 2GiB limit for responses by default.</p>

<pre>  # Extract JSON values
  say $msg-&gt;json-&gt;{foo}{bar}[23];
  say $msg-&gt;json('/foo/bar/23');
</pre> <h3>parse</h3>
<pre>  $msg = $msg-&gt;parse('HTTP/1.1 200 OK...');
</pre>
<p>Parse message chunk.</p> <h3>save_to</h3>
<pre>  $msg = $msg-&gt;save_to('/some/path/index.html');
</pre>
<p>Save message body to a file.</p> <h3>start_line_size</h3>
<pre>  my $size = $msg-&gt;start_line_size;
</pre>
<p>Size of the start-line in bytes. Meant to be overloaded in a subclass.</p> <h3>text</h3>
<pre>  my $str = $msg-&gt;text;
</pre>
<p>Retrieve &quot;body&quot; and try to decode it with &quot;charset&quot; in Mojo::Content or &quot;default_charset&quot;.</p> <h3>to_string</h3>
<pre>  my $str = $msg-&gt;to_string;
</pre>
<p>Render whole message. Note that this method finalizes the message, and that it might not be possible to render the same message twice if content was generated dynamically.</p> <h3>upload</h3>
<pre>  my $upload = $msg-&gt;upload('foo');
</pre>
<p>Access &quot;multipart/form-data&quot; file uploads, usually Mojo::Upload objects. If there are multiple uploads sharing the same name, and you want to access more than just the last one, you can use &quot;every_upload&quot;. Note that this method caches all data, so it should not be called before the entire message body has been received.</p>

<pre>  # Get content of uploaded file
  say $msg-&gt;upload('foo')-&gt;asset-&gt;slurp;
</pre> <h3>uploads</h3>
<pre>  my $uploads = $msg-&gt;uploads;
</pre>
<p>All &quot;multipart/form-data&quot; file uploads, usually Mojo::Upload objects.</p>

<pre>  # Names of all uploads
  say $_-&gt;name for @{$msg-&gt;uploads};
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
