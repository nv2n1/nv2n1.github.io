---
title: "Furl::HTTP(3)"
name: "furl-http"
section: "3"
letter: "f"
url: "/docs/linux/man/3-furl-http/"
description: "Furl::HTTP – Low level interface to Furl"
---

<p>Furl::HTTP – Low level interface to Furl</p> <h2>SYNOPSIS</h2>
<pre><code>    use Furl;
    my $furl = Furl::HTTP-&gt;new(
        agent   =&gt; 'MyGreatUA/2.0',
        timeout =&gt; 10,
    );
    my ($minor_version, $code, $msg, $headers, $body) = $furl-&gt;request(
        method     =&gt; 'GET',
        host       =&gt; 'example.com',
        port       =&gt; 80,
        path_query =&gt; '/'
    );
    # or
    # Accept-Encoding is supported but optional
    $furl = Furl-&gt;new(
        headers =&gt; [ 'Accept-Encoding' =&gt; 'gzip' ],
    );
    my $body = $furl-&gt;get('http://example.com/some/compressed');</code></pre><h2>DESCRIPTION</h2>
<p>Furl is yet another HTTP client library. LWP is the de facto standard HTTP client for Perl 5, but it is too slow for some critical jobs, and too complex for weekend hacking. Furl resolves these issues. Enjoy it!</p> <h2>INTERFACE</h2> <h3>Class Methods</h3>
<p><i>&quot;Furl::HTTP-&gt;new(%args | \%args) :Furl&quot;</i><i></i></p>
<p>Creates and returns a new Furl client with <i>%args</i><i></i>. Dies on errors.</p>
<p><i>%args</i><i></i> might be:</p>
<dl> 
<dt>agent :Str = &quot;Furl/$VERSION&quot;</dt> 
 
<dt>timeout :Int = 10</dt> 
<dd>Seconds until the call to $furl-&gt;request returns a timeout error (as an internally generated 500 error). The timeout might not be accurate since some underlying modules / built-ins function may block longer than the specified timeout. See the &quot;FAQ&quot; for how to support timeout during name resolution.</dd> 
<dt>inactivity_timeout :Int = 600</dt> 
<dd>An inactivity timer for TCP read/write (in seconds). $furl-&gt;request returns a timeout error if no additional data arrives (or is sent) within the specified threshold.</dd> 
<dt>max_redirects :Int = 7</dt> 
 
<dt>proxy :Str</dt> 
 
<dt>no_proxy :Str</dt> 
 
<dt>headers :ArrayRef</dt> 
 
<dt>header_format :Int = HEADERS_AS_ARRAYREF</dt> 
<dd>This option choose return value format of &quot;$furl-&gt;request&quot;. <p>This option allows HEADERS_NONE or HEADERS_AS_ARRAYREF.</p> <p><b>HEADERS_AS_ARRAYREF</b> is a default value. This makes <b>$headers</b><b></b> as ArrayRef.</p> <p><b>HEADERS_NONE</b> makes <b>$headers</b><b></b> as undef. Furl does not return parsing result of headers. You should take needed headers from <b>special_headers</b>.</p> </dd> 
<dt>connection_pool :Object</dt> 
<dd>This is the connection pool object for keep-alive requests. By default, it is a instance of Furl::ConnectionCache. <p>You may not customize this variable otherwise to use Coro. This attribute requires a duck type object. It has two methods, &quot;$obj-&gt;steal($host, $port&quot; and &quot;$obj-&gt;push($host, $port, $sock)&quot;.</p> </dd> 
<dt>stop_if :CodeRef</dt> 
<dd>A callback function that is called by Furl after when a blocking function call returns EINTR. Furl will abort the HTTP request and return immediately if the callback returns true. Otherwise the operation is continued (the default behaviour).</dd> 
<dt>get_address :CodeRef</dt> 
<dd>A callback function to override the default address resolution logic. Takes three arguments: ($hostname, $port, $timeout_in_seconds) and returns: ($sockaddr, $errReason). If the returned $sockaddr is undef, then the resolution is considered as a failure and $errReason is propagated to the caller.</dd> 
<dt>inet_aton :CodeRef</dt> 
<dd>Deprecated. New applications should use <b>get_address</b> instead. <p>A callback function to customize name resolution. Takes two arguments: ($hostname, $timeout_in_seconds). If omitted, Furl calls Socket::inet_aton.</p> </dd> 
<dt>ssl_opts :HashRef</dt> 
<dd>SSL configuration used on https requests, passed directly to &quot;IO::Socket::SSL-&gt;new()&quot;, <p>for example:</p>  <pre>    use IO::Socket::SSL;
    my $ua = Furl::HTTP-&gt;new(
        ssl_opts =&gt; {
            SSL_verify_mode =&gt; SSL_VERIFY_PEER(),
        },
    });
    </pre> <p>See IO::Socket::SSL for details.</p> </dd>
</dl> <h3>Instance Methods</h3>
<p><i>&quot;$furl-&gt;request(%args) :($protocol_minor_version, $code, $msg, \@headers, $body)&quot;</i><i></i></p>
<p>Sends an HTTP request to a specified URL and returns a protocol minor version, status code, status message, response headers, response body respectively.</p>
<p><i>%args</i><i></i> might be:</p>
<dl> 
<dt>scheme :Str = &quot;http&quot;</dt> 
<dd>Protocol scheme. May be &quot;http&quot; or &quot;https&quot;.</dd> 
<dt>host :Str</dt> 
<dd>Server host to connect. <p>You must specify at least &quot;host&quot; or &quot;url&quot;.</p> </dd> 
<dt>port :Int = 80</dt> 
<dd>Server port to connect. The default is 80 on &quot;scheme =&gt; 'http'&quot;, or 443 on &quot;scheme =&gt; 'https'&quot;.</dd> 
<dt>path_query :Str = &quot;/&quot;</dt> 
<dd>Path and query to request.</dd> 
<dt>url :Str</dt> 
<dd>URL to request. <p>You can use &quot;url&quot; instead of &quot;scheme&quot;, &quot;host&quot;, &quot;port&quot; and &quot;path_query&quot;.</p> </dd> 
<dt>headers :ArrayRef</dt> 
<dd>HTTP request headers. e.g. &quot;headers =&gt; [ 'Accept-Encoding' =&gt; 'gzip' ]&quot;.</dd> 
<dt>content : Str | ArrayRef[Str] | HashRef[Str] | FileHandle</dt> 
<dd>Content to request.</dd> 
<dt>write_file : FileHandle</dt> 
<dd>If this parameter is set, the response content will be saved here instead of in the response object. <p>It's like a &quot;:content_file&quot; in LWP::UserAgent.</p> </dd> 
<dt>write_code : CodeRef</dt> 
<dd>If a callback is provided with the &quot;write_code&quot; option then this function will be called for each chunk of the response content as it is received from the server. <p>It's like a &quot;:content_cb&quot; in LWP::UserAgent.</p> </dd>
</dl>
<p>The request() method assumes the first argument to be an instance of &quot;HTTP::Request&quot; if the arguments are an odd number:</p>

<pre>    my $req = HTTP::Request-&gt;new(...);
    my @res = $furl-&gt;request($req); # allowed
</pre>
<p>You must encode all the queries or this method will die, saying &quot;Wide character in ...&quot;.</p>
<p><i>&quot;$furl-&gt;get($url :Str, $headers :ArrayRef[Str] )&quot;</i><i></i></p>
<p>This is an easy-to-use alias to request(), sending the &quot;GET&quot; method.</p>
<p><i>&quot;$furl-&gt;head($url :Str, $headers :ArrayRef[Str] )&quot;</i><i></i></p>
<p>This is an easy-to-use alias to request(), sending the &quot;HEAD&quot; method.</p>
<p><i>&quot;$furl-&gt;post($url :Str, $headers :ArrayRef[Str], $content :Any)&quot;</i><i></i></p>
<p>This is an easy-to-use alias to request(), sending the &quot;POST&quot; method.</p>
<p><i>&quot;$furl-&gt;put($url :Str, $headers :ArrayRef[Str], $content :Any)&quot;</i><i></i></p>
<p>This is an easy-to-use alias to request(), sending the &quot;PUT&quot; method.</p>
<p><i>&quot;$furl-&gt;delete($url :Str, $headers :ArrayRef[Str] )&quot;</i><i></i></p>
<p>This is an easy-to-use alias to request(), sending the &quot;DELETE&quot; method.</p> <h2>FAQ</h2>
<dl> 
<dt>Why IO::Socket::SSL?</dt> 
<dd>Net::SSL is not well documented.</dd> 
<dt>Why is env_proxy optional?</dt> 
<dd>Environment variables are highly dependent on each users' environment, and we think it may confuse users when something doesn't go right.</dd> 
<dt>What operating systems are supported?</dt> 
<dd>Linux 2.6 or higher, OSX Tiger or higher, Windows XP or higher. <p>And other operating systems will be supported if you send a patch.</p> </dd> 
<dt>Why doesn't Furl support chunked upload?</dt> 
<dd>There are reasons why chunked POST/PUTs should not be used in general. <p>First, you cannot send chunked requests unless the peer server at the other end of the established TCP connection is known to be a HTTP/1.1 server.</p> <p>Second, HTTP/1.1 servers disconnect their persistent connection quite quickly (compared to the time they wait for the first request), so it is not a good idea to post non-idempotent requests (e.g. POST, PUT, etc.) as a succeeding request over persistent connections.</p> <p>These facts together makes using chunked requests virtually impossible (unless you _know_ that the server supports HTTP/1.1), and this is why we decided that supporting the feature is NOT of high priority.</p> </dd> 
<dt>How do you build the response content as it arrives?</dt> 
<dd>You can use IO::Callback for this purpose.  <pre>    my $fh = IO::Callback-&gt;new(
        '&lt;',
        sub {
            my $x = shift @data;
            $x ? &quot;-$x&quot; : undef;
        }
    );
    my ( $code, $msg, $headers, $content ) =
      $furl-&gt;put( &quot;http://127.0.0.1:$port/&quot;, [ 'Content-Length' =&gt; $len ], $fh,
      );
    </pre> </dd> 
<dt>How do you use gzip/deflate compressed communication?</dt> 
<dd>Add an <b>Accept-Encoding</b> header to your request. Furl inflates response bodies transparently according to the <b>Content-Encoding</b> response header.</dd> 
<dt>How do you use multipart/form-data?</dt> 
<dd>You can use multipart/form-data with HTTP::Request::Common.  <pre>    use HTTP::Request::Common;
    my $furl = Furl-&gt;new();
    $req = POST 'http://www.perl.org/survey.cgi',
      Content_Type =&gt; 'form-data',
      Content      =&gt; [
        name   =&gt; 'Hiromu Tokunaga',
        email  =&gt; 'tokuhirom@example.com',
        gender =&gt; 'F',
        born   =&gt; '1978',
        init   =&gt; [&quot;$ENV{HOME}/.profile&quot;],
      ];
    $furl-&gt;request($req);
    </pre> <p>Native multipart/form-data support for Furl is available if you can send a patch for me.</p> </dd> 
<dt>How do you use Keep-Alive and what happens on the HEAD method?</dt> 
<dd>Furl supports HTTP/1.1, hence &quot;Keep-Alive&quot;. However, if you use the HEAD method, the connection is closed immediately. <p>RFC 2616 section 9.4 says:</p>  <pre>    The HEAD method is identical to GET except that the server MUST NOT
    return a message-body in the response.
    </pre> <p>Some web applications, however, returns message bodies on the HEAD method, which might confuse &quot;Keep-Alive&quot; processes, so Furl closes connection in such cases.</p> <p>Anyway, the HEAD method is not so useful nowadays. The GET method and &quot;If-Modified-Since&quot; are more suitable to cache HTTP contents.</p> </dd> 
<dt>Why does Furl take longer than specified until it returns a timeout error?</dt> 
<dd>Although Furl itself supports timeout, some underlying modules / functions do not. And the most noticeable one is Socket::inet_aton, the function used for name resolution (a function that converts host names to IP addresses). If you need accurate and short timeout for name resolution, the use of Net::DNS::Lite is recommended. The following code snippet describes how to use the module in conjunction with Furl.  <pre>    use Net::DNS::Lite qw();
    my $furl = Furl-&gt;new(
        timeout   =&gt; $my_timeout_in_seconds,
        inet_aton =&gt; sub { Net::DNS::Lite::inet_aton(@_) },
    );
    </pre> </dd> 
<dt>How can I replace Host header instead of hostname?</dt> 
<dd>Furl::HTTP does not provide a way to replace the Host header because such a design leads to security issues. <p>If you want to send HTTP requests to a dedicated server (or a UNIX socket), you should use the <b>get_address</b> callback to designate the peer to which Furl should connect as <b>sockaddr</b>.</p> <p>The example below sends all requests to 127.0.0.1:8080.</p>  <pre>    my $ua = Furl::HTTP-&gt;new(
        get_address =&gt; sub {
            my ($host, $port, $timeout) = @_;
            pack_sockaddr_in(8080, inet_aton(&quot;127.0.0.1&quot;));
        },
    );
    my ($minor_version, $code, $msg, $headers, $body) = $furl-&gt;request(
        url =&gt; 'http://example.com/foo',
        method =&gt; 'GET'
    );
    </pre> </dd>
</dl> <h2>TODO</h2>
<pre>    - AnyEvent::Furl?
    - ipv6 support
    - better docs for NO_PROXY
</pre> <h2>OPTIONAL FEATURES</h2> <h3>Internationalized Domain Name (IDN)</h3>
<p>This feature requires Net::IDN::Encode.</p> <h3>SSL</h3>
<p>This feature requires IO::Socket::SSL.</p> <h3>Content-Encoding (deflate, gzip)</h3>
<p>This feature requires Compress::Raw::Zlib.</p> <h2>DEVELOPMENT</h2>
<p>To setup your environment:</p>

<pre>    $ git clone http://github.com/tokuhirom/Furl.git
    $ cd Furl
</pre>
<p>To get picohttpparser:</p>

<pre>    $ git submodule init
    $ git submodule update
    $ perl Makefile.PL
    $ make
    $ sudo make install
</pre> <h3>HOW TO CONTRIBUTE</h3>
<p>Please send the pull request via &lt;http://github.com/tokuhirom/Furl/&gt;.</p> <h2>SEE ALSO</h2>
<p>LWP</p>
<p>HTTP specs: &lt;http://www.w3.org/Protocols/HTTP/1.0/spec.html&gt; &lt;http://www.w3.org/Protocols/HTTP/1.1/spec.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
