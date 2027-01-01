---
title: "Mojo::Headers(3)"
name: "mojo-headers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojo-headers/"
description: "Mojo::Headers – HTTP headers"
---

<p>Mojo::Headers – HTTP headers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojo::Headers;
  # Parse
  my $headers = Mojo::Headers-&gt;new;
  $headers-&gt;parse("Content-Length: 42\x0d\x0a");
  $headers-&gt;parse("Content-Type: text/html\x0d\x0a\x0d\x0a");
  say $headers-&gt;content_length;
  say $headers-&gt;content_type;
  # Build
  my $headers = Mojo::Headers-&gt;new;
  $headers-&gt;content_length(42);
  $headers-&gt;content_type('text/plain');
  say $headers-&gt;to_string;</code></pre><h2>DESCRIPTION</h2>
<p>Mojo::Headers is a container for HTTP headers, based on RFC 7230 &lt;https://tools.ietf.org/html/rfc7230&gt; and RFC 7231 &lt;https://tools.ietf.org/html/rfc7231&gt;.</p> <h2>ATTRIBUTES</h2>
<p>Mojo::Headers implements the following attributes.</p> <h3>max_line_size</h3>
<pre>  my $size = $headers-&gt;max_line_size;
  $headers = $headers-&gt;max_line_size(1024);
</pre>
<p>Maximum header line size in bytes, defaults to the value of the &quot;MOJO_MAX_LINE_SIZE&quot; environment variable or 8192 (8KiB).</p> <h3>max_lines</h3>
<pre>  my $num  = $headers-&gt;max_lines;
  $headers = $headers-&gt;max_lines(200);
</pre>
<p>Maximum number of header lines, defaults to the value of the &quot;MOJO_MAX_LINES&quot; environment variable or 100.</p> <h2>METHODS</h2>
<p>Mojo::Headers inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>add</h3>
<pre>  $headers = $headers-&gt;add(Foo =&gt; 'one value');
  $headers = $headers-&gt;add(Foo =&gt; 'first value', 'second value');
</pre>
<p>Add header with one or more lines.</p>

<pre>  # &quot;Vary: Accept
  #  Vary: Accept-Encoding&quot;
  $headers-&gt;add(Vary =&gt; 'Accept')-&gt;add(Vary =&gt; 'Accept-Encoding')-&gt;to_string;
</pre> <h3>append</h3>
<pre>  $headers = $headers-&gt;append(Vary =&gt; 'Accept-Encoding');
</pre>
<p>Append value to header and flatten it if necessary.</p>

<pre>  # &quot;Vary: Accept&quot;
  $headers-&gt;append(Vary =&gt; 'Accept')-&gt;to_string;
  # &quot;Vary: Accept, Accept-Encoding&quot;
  $headers-&gt;vary('Accept')-&gt;append(Vary =&gt; 'Accept-Encoding')-&gt;to_string;
</pre> <h3>clone</h3>
<pre>  my $clone = $headers-&gt;clone;
</pre>
<p>Return a new Mojo::Headers object cloned from these headers.</p> <h3>dehop</h3>
<pre>  $headers = $headers-&gt;dehop;
</pre>
<p>Remove hop-by-hop headers that should not be retransmitted.</p> <h3>every_header</h3>
<pre>  my $all = $headers-&gt;every_header('Location');
</pre>
<p>Similar to &quot;header&quot;, but returns all headers sharing the same name as an array reference.</p>

<pre>  # Get first header value
  say $headers-&gt;every_header('Location')-&gt;[0];
</pre> <h3>from_hash</h3>
<pre>  $headers = $headers-&gt;from_hash({'Cookie' =&gt; 'a=b'});
  $headers = $headers-&gt;from_hash({'Cookie' =&gt; ['a=b', 'c=d']});
  $headers = $headers-&gt;from_hash({});
</pre>
<p>Parse headers from a hash reference, an empty hash removes all headers.</p> <h3>header</h3>
<pre>  my $value = $headers-&gt;header('Foo');
  $headers  = $headers-&gt;header(Foo =&gt; 'one value');
  $headers  = $headers-&gt;header(Foo =&gt; 'first value', 'second value');
</pre>
<p>Get or replace the current header values.</p> <h3>is_finished</h3>
<pre>  my $bool = $headers-&gt;is_finished;
</pre>
<p>Check if header parser is finished.</p> <h3>is_limit_exceeded</h3>
<pre>  my $bool = $headers-&gt;is_limit_exceeded;
</pre>
<p>Check if headers have exceeded &quot;max_line_size&quot; or &quot;max_lines&quot;.</p> <h3>leftovers</h3>
<pre>  my $bytes = $headers-&gt;leftovers;
</pre>
<p>Get and remove leftover data from header parser.</p> <h3>names</h3>
<pre>  my $names = $headers-&gt;names;
</pre>
<p>Return an array reference with all currently defined headers.</p>

<pre>  # Names of all headers
  say for @{$headers-&gt;names};
</pre> <h3>parse</h3>
<pre>  $headers = $headers-&gt;parse(&quot;Content-Type: text/plain\x0d\x0a\x0d\x0a&quot;);
</pre>
<p>Parse formatted headers.</p> <h3>remove</h3>
<pre>  $headers = $headers-&gt;remove('Foo');
</pre>
<p>Remove a header.</p> <h3>to_hash</h3>
<pre>  my $single = $headers-&gt;to_hash;
  my $multi  = $headers-&gt;to_hash(1);
</pre>
<p>Turn headers into hash reference, array references to represent multiple headers with the same name are disabled by default.</p>

<pre>  say $headers-&gt;to_hash-&gt;{DNT};
</pre> <h3>to_string</h3>
<pre>  my $str = $headers-&gt;to_string;
</pre>
<p>Turn headers into a string, suitable for HTTP messages.</p> <h2>ADDITIONAL METHODS</h2>
<p>Additionally, the following shortcuts are available, for accessing and manipulating commonly-used headers:</p> <h3>accept</h3>
<pre>  my $accept = $headers-&gt;accept;
  $headers   = $headers-&gt;accept('application/json');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Accept&quot; header.</p> <h3>accept_charset</h3>
<pre>  my $charset = $headers-&gt;accept_charset;
  $headers    = $headers-&gt;accept_charset('UTF-8');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Accept-Charset&quot; header.</p> <h3>accept_encoding</h3>
<pre>  my $encoding = $headers-&gt;accept_encoding;
  $headers     = $headers-&gt;accept_encoding('gzip');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Accept-Encoding&quot; header.</p> <h3>accept_language</h3>
<pre>  my $language = $headers-&gt;accept_language;
  $headers     = $headers-&gt;accept_language('de, en');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Accept-Language&quot; header.</p> <h3>accept_ranges</h3>
<pre>  my $ranges = $headers-&gt;accept_ranges;
  $headers   = $headers-&gt;accept_ranges('bytes');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Accept-Ranges&quot; header.</p> <h3>access_control_allow_origin</h3>
<pre>  my $origin = $headers-&gt;access_control_allow_origin;
  $headers   = $headers-&gt;access_control_allow_origin('*');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Access-Control-Allow-Origin&quot; header from Cross-Origin Resource Sharing &lt;https://www.w3.org/TR/cors/&gt;.</p> <h3>allow</h3>
<pre>  my $allow = $headers-&gt;allow;
  $headers  = $headers-&gt;allow('GET, POST');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Allow&quot; header.</p> <h3>authorization</h3>
<pre>  my $authorization = $headers-&gt;authorization;
  $headers          = $headers-&gt;authorization('Basic Zm9vOmJhcg==');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Authorization&quot; header.</p> <h3>cache_control</h3>
<pre>  my $cache_control = $headers-&gt;cache_control;
  $headers          = $headers-&gt;cache_control('max-age=1, no-cache');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Cache-Control&quot; header.</p> <h3>connection</h3>
<pre>  my $connection = $headers-&gt;connection;
  $headers       = $headers-&gt;connection('close');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Connection&quot; header.</p> <h3>content_disposition</h3>
<pre>  my $disposition = $headers-&gt;content_disposition;
  $headers        = $headers-&gt;content_disposition('foo');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Content-Disposition&quot; header.</p> <h3>content_encoding</h3>
<pre>  my $encoding = $headers-&gt;content_encoding;
  $headers     = $headers-&gt;content_encoding('gzip');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Content-Encoding&quot; header.</p> <h3>content_language</h3>
<pre>  my $language = $headers-&gt;content_language;
  $headers     = $headers-&gt;content_language('en');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Content-Language&quot; header.</p> <h3>content_length</h3>
<pre>  my $len  = $headers-&gt;content_length;
  $headers = $headers-&gt;content_length(4000);
</pre>
<p>Get or replace current header value, shortcut for the &quot;Content-Length&quot; header.</p> <h3>content_location</h3>
<pre>  my $location = $headers-&gt;content_location;
  $headers     = $headers-&gt;content_location('http://127.0.0.1/foo');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Content-Location&quot; header.</p> <h3>content_range</h3>
<pre>  my $range = $headers-&gt;content_range;
  $headers  = $headers-&gt;content_range('bytes 2-8/100');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Content-Range&quot; header.</p> <h3>content_security_policy</h3>
<pre>  my $policy = $headers-&gt;content_security_policy;
  $headers   = $headers-&gt;content_security_policy('default-src https:');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Content-Security-Policy&quot; header from Content Security Policy 1.0 &lt;https://www.w3.org/TR/CSP/&gt;.</p> <h3>content_type</h3>
<pre>  my $type = $headers-&gt;content_type;
  $headers = $headers-&gt;content_type('text/plain');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Content-Type&quot; header.</p> <h3>cookie</h3>
<pre>  my $cookie = $headers-&gt;cookie;
  $headers   = $headers-&gt;cookie('f=b');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Cookie&quot; header from RFC 6265 &lt;https://tools.ietf.org/html/rfc6265&gt;.</p> <h3>date</h3>
<pre>  my $date = $headers-&gt;date;
  $headers = $headers-&gt;date('Sun, 17 Aug 2008 16:27:35 GMT');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Date&quot; header.</p> <h3>dnt</h3>
<pre>  my $dnt  = $headers-&gt;dnt;
  $headers = $headers-&gt;dnt(1);
</pre>
<p>Get or replace current header value, shortcut for the &quot;DNT&quot; (Do Not Track) header, which has no specification yet, but is very commonly used.</p> <h3>etag</h3>
<pre>  my $etag = $headers-&gt;etag;
  $headers = $headers-&gt;etag('&quot;abc321&quot;');
</pre>
<p>Get or replace current header value, shortcut for the &quot;ETag&quot; header.</p> <h3>expect</h3>
<pre>  my $expect = $headers-&gt;expect;
  $headers   = $headers-&gt;expect('100-continue');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Expect&quot; header.</p> <h3>expires</h3>
<pre>  my $expires = $headers-&gt;expires;
  $headers    = $headers-&gt;expires('Thu, 01 Dec 1994 16:00:00 GMT');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Expires&quot; header.</p> <h3>host</h3>
<pre>  my $host = $headers-&gt;host;
  $headers = $headers-&gt;host('127.0.0.1');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Host&quot; header.</p> <h3>if_modified_since</h3>
<pre>  my $date = $headers-&gt;if_modified_since;
  $headers = $headers-&gt;if_modified_since('Sun, 17 Aug 2008 16:27:35 GMT');
</pre>
<p>Get or replace current header value, shortcut for the &quot;If-Modified-Since&quot; header.</p> <h3>if_none_match</h3>
<pre>  my $etag = $headers-&gt;if_none_match;
  $headers = $headers-&gt;if_none_match('&quot;abc321&quot;');
</pre>
<p>Get or replace current header value, shortcut for the &quot;If-None-Match&quot; header.</p> <h3>last_modified</h3>
<pre>  my $date = $headers-&gt;last_modified;
  $headers = $headers-&gt;last_modified('Sun, 17 Aug 2008 16:27:35 GMT');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Last-Modified&quot; header.</p> <h3>link</h3>
<pre>  my $link = $headers-&gt;link;
  $headers = $headers-&gt;link('&lt;http://127.0.0.1/foo/3&gt;; rel=&quot;next&quot;');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Link&quot; header from RFC 5988 &lt;https://tools.ietf.org/html/rfc5988&gt;.</p> <h3>links</h3>
<pre>  my $links = $headers-&gt;links;
  $headers  = $headers-&gt;links({next =&gt; 'http://example.com/foo', prev =&gt; 'http://example.com/bar'});
</pre>
<p>Get or set web links from or to &quot;Link&quot; header according to RFC 5988 &lt;http://tools.ietf.org/html/rfc5988&gt;.</p>

<pre>  # Extract information about next page
  say $headers-&gt;links-&gt;{next}{link};
  say $headers-&gt;links-&gt;{next}{title};
</pre> <h3>location</h3>
<pre>  my $location = $headers-&gt;location;
  $headers     = $headers-&gt;location('http://127.0.0.1/foo');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Location&quot; header.</p> <h3>origin</h3>
<pre>  my $origin = $headers-&gt;origin;
  $headers   = $headers-&gt;origin('http://example.com');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Origin&quot; header from RFC 6454 &lt;https://tools.ietf.org/html/rfc6454&gt;.</p> <h3>proxy_authenticate</h3>
<pre>  my $authenticate = $headers-&gt;proxy_authenticate;
  $headers         = $headers-&gt;proxy_authenticate('Basic &quot;realm&quot;');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Proxy-Authenticate&quot; header.</p> <h3>proxy_authorization</h3>
<pre>  my $authorization = $headers-&gt;proxy_authorization;
  $headers          = $headers-&gt;proxy_authorization('Basic Zm9vOmJhcg==');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Proxy-Authorization&quot; header.</p> <h3>range</h3>
<pre>  my $range = $headers-&gt;range;
  $headers  = $headers-&gt;range('bytes=2-8');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Range&quot; header.</p> <h3>referer</h3>
<pre>  my $referrer = $headers-&gt;referer;
  $headers     = $headers-&gt;referer('http://example.com');
</pre>
<p>Alias for &quot;referrer&quot;.</p> <h3>referrer</h3>
<pre>  my $referrer = $headers-&gt;referrer;
  $headers     = $headers-&gt;referrer('http://example.com');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Referer&quot; header, there was a typo in RFC 2068 &lt;https://tools.ietf.org/html/rfc2068&gt; which resulted in &quot;Referer&quot; becoming an official header.</p> <h3>sec_websocket_accept</h3>
<pre>  my $accept = $headers-&gt;sec_websocket_accept;
  $headers   = $headers-&gt;sec_websocket_accept('s3pPLMBiTxaQ9kYGzzhZRbK+xOo=');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Sec-WebSocket-Accept&quot; header from RFC 6455 &lt;https://tools.ietf.org/html/rfc6455&gt;.</p> <h3>sec_websocket_extensions</h3>
<pre>  my $extensions = $headers-&gt;sec_websocket_extensions;
  $headers       = $headers-&gt;sec_websocket_extensions('foo');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Sec-WebSocket-Extensions&quot; header from RFC 6455 &lt;https://tools.ietf.org/html/rfc6455&gt;.</p> <h3>sec_websocket_key</h3>
<pre>  my $key  = $headers-&gt;sec_websocket_key;
  $headers = $headers-&gt;sec_websocket_key('dGhlIHNhbXBsZSBub25jZQ==');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Sec-WebSocket-Key&quot; header from RFC 6455 &lt;https://tools.ietf.org/html/rfc6455&gt;.</p> <h3>sec_websocket_protocol</h3>
<pre>  my $proto = $headers-&gt;sec_websocket_protocol;
  $headers  = $headers-&gt;sec_websocket_protocol('sample');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Sec-WebSocket-Protocol&quot; header from RFC 6455 &lt;https://tools.ietf.org/html/rfc6455&gt;.</p> <h3>sec_websocket_version</h3>
<pre>  my $version = $headers-&gt;sec_websocket_version;
  $headers    = $headers-&gt;sec_websocket_version(13);
</pre>
<p>Get or replace current header value, shortcut for the &quot;Sec-WebSocket-Version&quot; header from RFC 6455 &lt;https://tools.ietf.org/html/rfc6455&gt;.</p> <h3>server</h3>
<pre>  my $server = $headers-&gt;server;
  $headers   = $headers-&gt;server('Mojo');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Server&quot; header.</p> <h3>server_timing</h3>
<pre>  my $timing = $headers-&gt;server_timing;
  $headers   = $headers-&gt;server_timing('app;desc=Mojolicious;dur=0.0001');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Server-Timing&quot; header from Server Timing &lt;https://www.w3.org/TR/server-timing/&gt;.</p> <h3>set_cookie</h3>
<pre>  my $cookie = $headers-&gt;set_cookie;
  $headers   = $headers-&gt;set_cookie('f=b; path=/');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Set-Cookie&quot; header from RFC 6265 &lt;https://tools.ietf.org/html/rfc6265&gt;.</p> <h3>status</h3>
<pre>  my $status = $headers-&gt;status;
  $headers   = $headers-&gt;status('200 OK');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Status&quot; header from RFC 3875 &lt;https://tools.ietf.org/html/rfc3875&gt;.</p> <h3>strict_transport_security</h3>
<pre>  my $policy = $headers-&gt;strict_transport_security;
  $headers   = $headers-&gt;strict_transport_security('max-age=31536000');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Strict-Transport-Security&quot; header from RFC 6797 &lt;https://tools.ietf.org/html/rfc6797&gt;.</p> <h3>te</h3>
<pre>  my $te   = $headers-&gt;te;
  $headers = $headers-&gt;te('chunked');
</pre>
<p>Get or replace current header value, shortcut for the &quot;TE&quot; header.</p> <h3>trailer</h3>
<pre>  my $trailer = $headers-&gt;trailer;
  $headers    = $headers-&gt;trailer('X-Foo');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Trailer&quot; header.</p> <h3>transfer_encoding</h3>
<pre>  my $encoding = $headers-&gt;transfer_encoding;
  $headers     = $headers-&gt;transfer_encoding('chunked');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Transfer-Encoding&quot; header.</p> <h3>upgrade</h3>
<pre>  my $upgrade = $headers-&gt;upgrade;
  $headers    = $headers-&gt;upgrade('websocket');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Upgrade&quot; header.</p> <h3>user_agent</h3>
<pre>  my $agent = $headers-&gt;user_agent;
  $headers  = $headers-&gt;user_agent('Mojo/1.0');
</pre>
<p>Get or replace current header value, shortcut for the &quot;User-Agent&quot; header.</p> <h3>vary</h3>
<pre>  my $vary = $headers-&gt;vary;
  $headers = $headers-&gt;vary('*');
</pre>
<p>Get or replace current header value, shortcut for the &quot;Vary&quot; header.</p> <h3>www_authenticate</h3>
<pre>  my $authenticate = $headers-&gt;www_authenticate;
  $headers         = $headers-&gt;www_authenticate('Basic realm=&quot;realm&quot;');
</pre>
<p>Get or replace current header value, shortcut for the &quot;WWW-Authenticate&quot; header.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
