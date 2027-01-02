---
title: "Furl(3)"
name: "furl"
section: "3"
letter: "f"
url: "/docs/linux/man/3-furl/"
description: "Furl – Lightning-fast URL fetcher"
---

<p>Furl – Lightning-fast URL fetcher</p> <h2>SYNOPSIS</h2>
<pre><code>    use Furl;
    my $furl = Furl-&gt;new(
        agent   =&gt; 'MyGreatUA/2.0',
        timeout =&gt; 10,
    );
    my $res = $furl-&gt;get('http://example.com/');
    die $res-&gt;status_line unless $res-&gt;is_success;
    print $res-&gt;content;
    my $res = $furl-&gt;post(
        'http://example.com/', # URL
        [...],                 # headers
        [ foo =&gt; 'bar' ],      # form data (HashRef/FileHandle are also okay)
    );
    # Accept-Encoding is supported but optional
    $furl = Furl-&gt;new(
        headers =&gt; [ 'Accept-Encoding' =&gt; 'gzip' ],
    );
    my $body = $furl-&gt;get('http://example.com/some/compressed');</code></pre><h2>DESCRIPTION</h2>
<p>Furl is yet another HTTP client library. LWP is the de facto standard HTTP client for Perl 5, but it is too slow for some critical jobs, and too complex for weekend hacking. Furl resolves these issues. Enjoy it!</p> <h2>INTERFACE</h2> <h3>Class Methods</h3>
<p><i>&quot;Furl-&gt;new(%args | \%args) :Furl&quot;</i><i></i></p>
<p>Creates and returns a new Furl client with <i>%args</i><i></i>. Dies on errors.</p>
<p><i>%args</i><i></i> might be:</p>
<dl> 
<dt>agent :Str = &quot;Furl/$VERSION&quot;</dt> 
 
<dt>timeout :Int = 10</dt> 
 
<dt>max_redirects :Int = 7</dt> 
 
<dt>capture_request :Bool = false</dt> 
<dd>If this parameter is true, Furl::HTTP captures raw request string. You can get it by &quot;$res-&gt;captured_req_headers&quot; and &quot;$res-&gt;captured_req_content&quot;.</dd> 
<dt>proxy :Str</dt> 
 
<dt>no_proxy :Str</dt> 
 
<dt>headers :ArrayRef</dt> 
 
<dt>cookie_jar :Object</dt> 
<dd>(EXPERIMENTAL) <p>An instance of HTTP::CookieJar or equivalent class that supports the add and cookie_header methods</p> </dd>
</dl> <h3>Instance Methods</h3>
<p><i>&quot;$furl-&gt;request([$request,] %args) :Furl::Response&quot;</i><i></i></p>
<p>Sends an HTTP request to a specified URL and returns a instance of Furl::Response.</p>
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
</dl>
<p>If the number of arguments is an odd number, this method assumes that the first argument is an instance of &quot;HTTP::Request&quot;. Remaining arguments can be any of the previously describe values (but currently there's no way to really utilize them, so don't use it)</p>

<pre>    my $req = HTTP::Request-&gt;new(...);
    my $res = $furl-&gt;request($req);
</pre>
<p>You can also specify an object other than HTTP::Request (e.g. Furl::Request), but the object must implement the following methods:</p>
<dl> 
<dt>uri</dt> 
 
<dt>method</dt> 
 
<dt>content</dt> 
 
<dt>headers</dt> 

</dl>
<p>These must return the same type of values as their counterparts in &quot;HTTP::Request&quot;.</p>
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
<p>This is an easy-to-use alias to request(), sending the &quot;DELETE&quot; method.</p>
<p><i>&quot;$furl-&gt;env_proxy()&quot;</i><i></i></p>
<p>Loads proxy settings from $ENV{HTTP_PROXY} and $ENV{NO_PROXY}.</p> <h2>TIPS</h2>
<dl> 
<dt>IO::Socket::SSL preloading</dt> 
<dd>Furl interprets the &quot;timeout&quot; argument as the maximum time the module is permitted to spend before returning an error. <p>The module also lazy-loads IO::Socket::SSL when an HTTPS request is being issued for the first time. Loading the module usually takes ~0.1 seconds.</p> <p>The time spent for loading the SSL module may become an issue in case you want to impose a very small timeout value for connection establishment. In such case, users are advised to preload the SSL module explicitly.</p> </dd>
</dl> <h2>FAQ</h2>
<dl> 
<dt>Does Furl depends on XS modules?</dt> 
<dd>No. Although some optional features require XS modules, basic features are available without XS modules. <p>Note that Furl requires HTTP::Parser::XS, which seems an XS module but includes a pure Perl backend, HTTP::Parser::XS::PP.</p> </dd> 
<dt>I need more speed.</dt> 
<dd>See Furl::HTTP, which provides the low level interface of Furl. It is faster than &quot;Furl.pm&quot; since Furl::HTTP does not create response objects.</dd> 
<dt>How do you use cookie_jar?</dt> 
<dd>Furl does not directly support the cookie_jar option available in LWP. You can use HTTP::Cookies, HTTP::Request, HTTP::Response like following.  <pre>    my $f = Furl-&gt;new();
    my $cookies = HTTP::Cookies-&gt;new();
    my $req = HTTP::Request-&gt;new(...);
    $cookies-&gt;add_cookie_header($req);
    my $res = $f-&gt;request($req)-&gt;as_http_response;
    $res-&gt;request($req);
    $cookies-&gt;extract_cookies($res);
    # and use $res.
    </pre> </dd> 
<dt>How do you limit the response content length?</dt> 
<dd>You can limit the content length by callback function.  <pre>    my $f = Furl-&gt;new();
    my $content = '';
    my $limit = 1_000_000;
    my %special_headers = ('content-length' =&gt; undef);
    my $res = $f-&gt;request(
        method          =&gt; 'GET',
        url             =&gt; $url,
        special_headers =&gt; \%special_headers,
        write_code      =&gt; sub {
            my ( $status, $msg, $headers, $buf ) = @_;
            if (($special_headers{'content-length'}||0) &gt; $limit || length($content) &gt; $limit) {
                die &quot;over limit: $limit&quot;;
            }
            $content .= $buf;
        }
    );
    </pre> </dd> 
<dt>How do you display the progress bar?</dt> 
<dd> <pre>    my $bar = Term::ProgressBar-&gt;new({count =&gt; 1024, ETA =&gt; 'linear'});
    $bar-&gt;minor(0);
    $bar-&gt;max_update_rate(1);
    my $f = Furl-&gt;new();
    my $content = '';
    my %special_headers = ('content-length' =&gt; undef);;
    my $did_set_target = 0;
    my $received_size = 0;
    my $next_update  = 0;
    $f-&gt;request(
        method          =&gt; 'GET',
        url             =&gt; $url,
        special_headers =&gt; \%special_headers,
        write_code      =&gt; sub {
            my ( $status, $msg, $headers, $buf ) = @_;
            unless ($did_set_target) {
                if ( my $cl = $special_headers{'content-length'} ) {
                    $bar-&gt;target($cl);
                    $did_set_target++;
                }
                else {
                    $bar-&gt;target( $received_size + 2 * length($buf) );
                }
            }
            $received_size += length($buf);
            $content .= $buf;
            $next_update = $bar-&gt;update($received_size)
            if $received_size &gt;= $next_update;
        }
    );
    </pre> </dd> 
<dt>HTTPS requests claims warnings!</dt> 
<dd>When you make https requests, IO::Socket::SSL may complain about it like:  <pre>    *******************************************************************
     Using the default of SSL_verify_mode of SSL_VERIFY_NONE for client
     is depreciated! Please set SSL_verify_mode to SSL_VERIFY_PEER
     together with SSL_ca_file|SSL_ca_path for verification.
     If you really don't want to verify the certificate and keep the
     connection open to Man-In-The-Middle attacks please set
     SSL_verify_mode explicitly to SSL_VERIFY_NONE in your application.
    *******************************************************************
    </pre> <p>You should set &quot;SSL_verify_mode&quot; explicitly with Furl's &quot;ssl_opts&quot;.</p>  <pre>    use IO::Socket::SSL;
    my $ua = Furl-&gt;new(
        ssl_opts =&gt; {
            SSL_verify_mode =&gt; SSL_VERIFY_PEER(),
        },
    );
    </pre> <p>See IO::Socket::SSL for details.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom@gmail.com&gt;</p>
<p>Fuji, Goro (gfx)</p> <h2>THANKS TO</h2>
<p>Kazuho Oku</p>
<p>mala</p>
<p>mattn</p>
<p>lestrrat</p>
<p>walf443</p>
<p>lestrrat</p>
<p>audreyt</p> <h2>SEE ALSO</h2>
<p>LWP</p>
<p>IO::Socket::SSL</p>
<p>Furl::HTTP</p>
<p>Furl::Response</p> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
