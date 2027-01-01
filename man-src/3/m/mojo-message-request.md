---
title: "Mojo::Message::Request(3)"
name: "mojo-message-request"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-message-request/"
description: "Mojo::Message::Request – HTTP request"
---

<p>Mojo::Message::Request – HTTP request</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Message::Request;
  # Parse
  my $req = Mojo::Message::Request-&gt;new;
  $req-&gt;parse("GET /foo HTTP/1.0\x0d\x0a");
  $req-&gt;parse("Content-Length: 12\x0d\x0a");
  $req-&gt;parse("Content-Type: text/plain\x0d\x0a\x0d\x0a");
  $req-&gt;parse('Hello World!');
  say $req-&gt;method;
  say $req-&gt;headers-&gt;content_type;
  say $req-&gt;body;
  # Build
  my $req = Mojo::Message::Request-&gt;new;
  $req-&gt;url-&gt;parse('http://127.0.0.1/foo/bar');
  $req-&gt;method('GET');
  say $req-&gt;to_string;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Message::Request is a container for HTTP requests, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt;, RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt;, RFC 7235 &lt;https://tools.ietf.org/html/rfc7235&gt; and RFC 2817 &lt;https://tools.ietf.org/html/rfc2817&gt;.</p> <h2>EVENTS</h2>
<p>Mojo::Message::Request inherits all events from Mojo::Message.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Message::Request inherits all attributes from Mojo::Message and implements the following new ones.</p> <h3>env</h3>
<pre>  my $env = $req-&gt;env;
  $req    = $req-&gt;env({PATH_INFO =&gt; '/'});
</pre>
<p>Direct access to the &quot;CGI&quot; or &quot;PSGI&quot; environment hash if available.</p>

<pre>  # Check CGI version
  my $version = $req-&gt;env-&gt;{GATEWAY_INTERFACE};
  # Check PSGI version
  my $version = $req-&gt;env-&gt;{'psgi.version'};
</pre> <h3>method</h3>
<pre>  my $method = $req-&gt;method;
  $req       = $req-&gt;method('POST');
</pre>
<p>HTTP request method, defaults to &quot;GET&quot;.</p> <h3>proxy</h3>
<pre>  my $url = $req-&gt;proxy;
  $req    = $req-&gt;proxy(Mojo::URL-&gt;new('http://127.0.0.1:3000'));
</pre>
<p>Proxy URL for request.</p> <h3>reverse_proxy</h3>
<pre>  my $bool = $req-&gt;reverse_proxy;
  $req     = $req-&gt;reverse_proxy($bool);
</pre>
<p>Request has been performed through a reverse proxy.</p> <h3>trusted_proxies</h3>
<pre>  my $proxies = $req-&gt;trusted_proxies;
  $req        = $req-&gt;trusted_proxies(['10.0.0.0/8', '127.0.0.1', '172.16.0.0/12', '192.168.0.0/16', 'fc00::/7']);
</pre>
<p>Trusted reverse proxies, addresses or networks in CIDR form.</p> <h3>request_id</h3>
<pre>  my $id = $req-&gt;request_id;
  $req   = $req-&gt;request_id('aee7d5d8');
</pre>
<p>Request ID, defaults to a reasonably unique value.</p> <h3>url</h3>
<pre>  my $url = $req-&gt;url;
  $req    = $req-&gt;url(Mojo::URL-&gt;new);
</pre>
<p>HTTP request URL, defaults to a Mojo::URL object.</p>

<pre>  # Get request information
  my $info = $req-&gt;url-&gt;to_abs-&gt;userinfo;
  my $host = $req-&gt;url-&gt;to_abs-&gt;host;
  my $path = $req-&gt;url-&gt;to_abs-&gt;path;
</pre> <h3>via_proxy</h3>
<pre>  my $bool = $req-&gt;via_proxy;
  $req     = $req-&gt;via_proxy($bool);
</pre>
<p>Request can be performed through a proxy server.</p> <h2>METHODS</h2>
<p>Mojo::Message::Request inherits all methods from Mojo::Message and implements the following new ones.</p> <h3>clone</h3>
<pre>  my $clone = $req-&gt;clone;
</pre>
<p>Return a new Mojo::Message::Request object cloned from this request if possible, otherwise return &quot;undef&quot;.</p> <h3>cookies</h3>
<pre>  my $cookies = $req-&gt;cookies;
  $req        = $req-&gt;cookies(Mojo::Cookie::Request-&gt;new);
  $req        = $req-&gt;cookies({name =&gt; 'foo', value =&gt; 'bar'});
</pre>
<p>Access request cookies, usually Mojo::Cookie::Request objects.</p>

<pre>  # Names of all cookies
  say $_-&gt;name for @{$req-&gt;cookies};
</pre> <h3>every_param</h3>
<pre>  my $values = $req-&gt;every_param('foo');
</pre>
<p>Similar to &quot;param&quot;, but returns all values sharing the same name as an array reference.</p>

<pre>  # Get first value
  say $req-&gt;every_param('foo')-&gt;[0];
</pre> <h3>extract_start_line</h3>
<pre>  my $bool = $req-&gt;extract_start_line(\$str);
</pre>
<p>Extract request-line from string.</p> <h3>fix_headers</h3>
<pre>  $req = $req-&gt;fix_headers;
</pre>
<p>Make sure request has all required headers.</p> <h3>get_start_line_chunk</h3>
<pre>  my $bytes = $req-&gt;get_start_line_chunk($offset);
</pre>
<p>Get a chunk of request-line data starting from a specific position. Note that this method finalizes the request.</p> <h3>is_handshake</h3>
<pre>  my $bool = $req-&gt;is_handshake;
</pre>
<p>Check &quot;Upgrade&quot; header for &quot;websocket&quot; value.</p> <h3>is_secure</h3>
<pre>  my $bool = $req-&gt;is_secure;
</pre>
<p>Check if connection is secure.</p> <h3>is_xhr</h3>
<pre>  my $bool = $req-&gt;is_xhr;
</pre>
<p>Check &quot;X-Requested-With&quot; header for &quot;XMLHttpRequest&quot; value.</p> <h3>param</h3>
<pre>  my $value = $req-&gt;param('foo');
</pre>
<p>Access &quot;GET&quot; and &quot;POST&quot; parameters extracted from the query string and &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; message body. If there are multiple values sharing the same name, and you want to access more than just the last one, you can use &quot;every_param&quot;. Note that this method caches all data, so it should not be called before the entire request body has been received. Parts of the request body need to be loaded into memory to parse &quot;POST&quot; parameters, so you have to make sure it is not excessively large. There's a 16MiB limit for requests by default.</p> <h3>params</h3>
<pre>  my $params = $req-&gt;params;
</pre>
<p>All &quot;GET&quot; and &quot;POST&quot; parameters extracted from the query string and &quot;application/x-www-form-urlencoded&quot; or &quot;multipart/form-data&quot; message body, usually a Mojo::Parameters object. Note that this method caches all data, so it should not be called before the entire request body has been received. Parts of the request body need to be loaded into memory to parse &quot;POST&quot; parameters, so you have to make sure it is not excessively large. There's a 16MiB limit for requests by default.</p>

<pre>  # Get parameter names and values
  my $hash = $req-&gt;params-&gt;to_hash;
</pre> <h3>parse</h3>
<pre>  $req = $req-&gt;parse('GET /foo/bar HTTP/1.1');
  $req = $req-&gt;parse({PATH_INFO =&gt; '/'});
</pre>
<p>Parse HTTP request chunks or environment hash.</p> <h3>query_params</h3>
<pre>  my $params = $req-&gt;query_params;
</pre>
<p>All &quot;GET&quot; parameters, usually a Mojo::Parameters object.</p>

<pre>  # Turn GET parameters to hash and extract value
  say $req-&gt;query_params-&gt;to_hash-&gt;{foo};
</pre> <h3>start_line_size</h3>
<pre>  my $size = $req-&gt;start_line_size;
</pre>
<p>Size of the request-line in bytes. Note that this method finalizes the request.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
