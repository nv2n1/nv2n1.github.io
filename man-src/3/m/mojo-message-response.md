---
title: "Mojo::Message::Response(3)"
name: "mojo-message-response"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-message-response/"
description: "Mojo::Message::Response – HTTP response"
---

<p>Mojo::Message::Response – HTTP response</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Message::Response;
  # Parse
  my $res = Mojo::Message::Response-&gt;new;
  $res-&gt;parse("HTTP/1.0 200 OK\x0d\x0a");
  $res-&gt;parse("Content-Length: 12\x0d\x0a");
  $res-&gt;parse("Content-Type: text/plain\x0d\x0a\x0d\x0a");
  $res-&gt;parse('Hello World!');
  say $res-&gt;code;
  say $res-&gt;headers-&gt;content_type;
  say $res-&gt;body;
  # Build
  my $res = Mojo::Message::Response-&gt;new;
  $res-&gt;code(200);
  $res-&gt;headers-&gt;content_type('text/plain');
  $res-&gt;body('Hello World!');
  say $res-&gt;to_string;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Message::Response is a container for HTTP responses, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt; and RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt;.</p> <h2>EVENTS</h2>
<p>Mojo::Message::Response inherits all events from Mojo::Message.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Message::Response inherits all attributes from Mojo::Message and implements the following new ones.</p> <h3>code</h3>
<pre>  my $code = $res-&gt;code;
  $res     = $res-&gt;code(200);
</pre>
<p>HTTP response status code.</p> <h3>max_message_size</h3>
<pre>  my $size = $res-&gt;max_message_size;
  $res     = $res-&gt;max_message_size(1024);
</pre>
<p>Maximum message size in bytes, defaults to the value of the &quot;MOJO_MAX_MESSAGE_SIZE&quot; environment variable or 2147483648 (2GiB). Setting the value to 0 will allow messages of indefinite size.</p> <h3>message</h3>
<pre>  my $msg = $res-&gt;message;
  $res    = $res-&gt;message('OK');
</pre>
<p>HTTP response status message.</p> <h2>METHODS</h2>
<p>Mojo::Message::Response inherits all methods from Mojo::Message and implements the following new ones.</p> <h3>cookies</h3>
<pre>  my $cookies = $res-&gt;cookies;
  $res        = $res-&gt;cookies(Mojo::Cookie::Response-&gt;new);
  $res        = $res-&gt;cookies({name =&gt; 'foo', value =&gt; 'bar'});
</pre>
<p>Access response cookies, usually Mojo::Cookie::Response objects.</p>

<pre>  # Names of all cookies
  say $_-&gt;name for @{$res-&gt;cookies};
</pre> <h3>default_message</h3>
<pre>  my $msg = $res-&gt;default_message;
  my $msg = $res-&gt;default_message(418);
</pre>
<p>Generate default response message for status code, defaults to using &quot;code&quot;.</p> <h3>extract_start_line</h3>
<pre>  my $bool = $res-&gt;extract_start_line(\$str);
</pre>
<p>Extract status-line from string.</p> <h3>fix_headers</h3>
<pre>  $res = $res-&gt;fix_headers;
</pre>
<p>Make sure response has all required headers.</p> <h3>get_start_line_chunk</h3>
<pre>  my $bytes = $res-&gt;get_start_line_chunk($offset);
</pre>
<p>Get a chunk of status-line data starting from a specific position. Note that this method finalizes the response.</p> <h3>is_client_error</h3>
<pre>  my $bool = $res-&gt;is_client_error;
</pre>
<p>Check if this response has a &quot;4xx&quot; status &quot;code&quot;.</p> <h3>is_empty</h3>
<pre>  my $bool = $res-&gt;is_empty;
</pre>
<p>Check if this response has a &quot;1xx&quot;, 204 or 304 status &quot;code&quot;.</p> <h3>is_error</h3>
<pre>  my $bool = $res-&gt;is_error;
</pre>
<p>Check if this response has a &quot;4xx&quot; or &quot;5xx&quot; status &quot;code&quot;.</p> <h3>is_info</h3>
<pre>  my $bool = $res-&gt;is_info;
</pre>
<p>Check if this response has a &quot;1xx&quot; status &quot;code&quot;.</p> <h3>is_redirect</h3>
<pre>  my $bool = $res-&gt;is_redirect;
</pre>
<p>Check if this response has a &quot;3xx&quot; status &quot;code&quot;.</p> <h3>is_server_error</h3>
<pre>  my $bool = $res-&gt;is_server_error;
</pre>
<p>Check if this response has a &quot;5xx&quot; status &quot;code&quot;.</p> <h3>is_success</h3>
<pre>  my $bool = $res-&gt;is_success;
</pre>
<p>Check if this response has a &quot;2xx&quot; status &quot;code&quot;.</p> <h3>start_line_size</h3>
<pre>  my $size = $req-&gt;start_line_size;
</pre>
<p>Size of the status-line in bytes. Note that this method finalizes the response.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
