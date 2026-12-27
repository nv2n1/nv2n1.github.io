---
title: "HTTP::Tiny(3)"
name: "http-tiny"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-tiny/"
description: "HTTP::Tiny – A small, simple, correct HTTP/1.1 client"
---

<p>HTTP::Tiny – A small, simple, correct HTTP/1.1 client</p> <h2>VERSION</h2>
<p>version 0.096</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Tiny;
    my $response = HTTP::Tiny-&gt;new-&gt;get('http://example.com/');
    die "Failed!\n" unless $response-&gt;{success};
    print "$response-&gt;{status} $response-&gt;{reason}\n";
    while (my ($k, $v) = each %{$response-&gt;{headers}}) {
        for (ref $v eq 'ARRAY' ? @$v : $v) {
            print "$k: $_\n";
        }
    }
    print $response-&gt;{content} if length $response-&gt;{content};</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple HTTP/1.1 client, designed for doing simple requests without the overhead of a large framework like LWP::UserAgent.</p>
<p>It is more correct and more complete than HTTP::Lite. It supports proxies and redirection. It also correctly resumes after EINTR.</p>
<p>If IO::Socket::IP 0.25 or later is installed, HTTP::Tiny will use it instead of IO::Socket::INET for transparent support for both IPv4 and IPv6.</p>
<p>Cookie support requires HTTP::CookieJar or an equivalent class.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $http = HTTP::Tiny-&gt;new( %attributes );
</pre>
<p>This constructor returns a new HTTP::Tiny object. Valid attributes include:</p>
<ul> <li>&quot;agent&quot; — A user-agent string (defaults to '&quot;HTTP-Tiny/$VERSION&quot;'). If &quot;agent&quot; — ends in a space character, the default user-agent string is appended.</li> <li>&quot;allow_credentialed_redirects&quot; - If a &quot;3XX&quot; redirects to a different scheme, host or port, by default HTTP::Tiny will strip away caller-supplied &quot;Authorization&quot;, &quot;Cookie&quot; and &quot;Proxy-Authorization&quot; headers from the redirected request and from all subsequent requests in the chain. Set this to a true value to revert to the legacy behavior of forwarding those headers. Default is &quot;false&quot;.</li> <li>&quot;allow_downgrade&quot; — If a &quot;3XX&quot; redirect changes the scheme from &quot;https&quot; to plain &quot;http&quot;, HTTP::Tiny will by default refuse to follow it, returning the &quot;3XX&quot; response. Set this to a true value to revert to the legacy behavior of redirecting &quot;https&quot; to &quot;http&quot;. Default is &quot;false&quot;.</li> <li>&quot;cookie_jar&quot; — An instance of HTTP::CookieJar — or equivalent class that supports the &quot;add&quot; and &quot;cookie_header&quot; methods</li> <li>&quot;default_headers&quot; — A hashref of default headers to apply to requests</li> <li>&quot;local_address&quot; — The local IP address to bind to</li> <li>&quot;keep_alive&quot; — Whether to reuse the last connection (if for the same scheme, host and port) (defaults to 1)</li> <li>&quot;keep_alive_timeout&quot; — How many seconds to keep a connection available for after a request (defaults to 0, unlimited)</li> <li>&quot;max_redirect&quot; — Maximum number of redirects allowed (defaults to 5)</li> <li>&quot;max_size&quot; — Maximum response size in bytes (only when not using a data callback). If defined, requests with responses larger than this will return a 599 status code.</li> <li>&quot;http_proxy&quot; — URL of a proxy server to use for HTTP connections (default is $ENV{http_proxy} — if set)</li> <li>&quot;https_proxy&quot; — URL of a proxy server to use for HTTPS connections (default is $ENV{https_proxy} — if set)</li> <li>&quot;proxy&quot; — URL of a generic proxy server for both HTTP and HTTPS connections (default is $ENV{all_proxy} — if set)</li> <li>&quot;no_proxy&quot; — List of domain suffixes that should not be proxied. Must be a comma-separated string or an array reference. (default is $ENV{no_proxy} —)</li> <li>&quot;timeout&quot; — Request timeout in seconds (default is 60) If a socket open, read or write takes longer than the timeout, the request response status code will be 599.</li> <li>&quot;verify_SSL&quot; — A boolean that indicates whether to validate the TLS/SSL certificate of an &quot;https&quot; — connection (default is true). Changed from false to true in version 0.083.</li> <li>&quot;SSL_options&quot; — A hashref of &quot;SSL_*&quot; — options to pass through to IO::Socket::SSL</li> <li>$ENV{PERL_HTTP_TINY_SSL_INSECURE_BY_DEFAULT} - Changes the default certificate verification behavior to not check server identity if set to 1. Only effective if &quot;verify_SSL&quot; is not set. Added in version 0.083.</li>
</ul>
<p>An accessor/mutator method exists for each attribute.</p>
<p>Passing an explicit &quot;undef&quot; for &quot;proxy&quot;, &quot;http_proxy&quot; or &quot;https_proxy&quot; will prevent getting the corresponding proxies from the environment.</p>
<p>Errors during request execution will result in a pseudo-HTTP status code of 599 and a reason of &quot;Internal Exception&quot;. The content field in the response will contain the text of the error.</p>
<p>The &quot;keep_alive&quot; parameter enables a persistent connection, but only to a single destination scheme, host and port. If any connection-relevant attributes are modified via accessor, or if the process ID or thread ID change, the persistent connection will be dropped. If you want persistent connections across multiple destinations, use multiple HTTP::Tiny objects.</p>
<p>The &quot;keep_alive_timeout&quot; parameter allows you to control how long a keep alive connection will be considered for reuse. By setting this lower than the server keep alive time, this allows you to avoid race conditions where the server closes the connection while preparing to write the request on a reused persistent connection.</p>
<p>See &quot;TLS/SSL SUPPORT&quot; for more on the &quot;verify_SSL&quot; and &quot;SSL_options&quot; attributes.</p> <h3>get|head|put|post|patch|delete</h3>
<pre>    $response = $http-&gt;get($url);
    $response = $http-&gt;get($url, \%options);
    $response = $http-&gt;head($url);
</pre>
<p>These methods are shorthand for calling request() for the given method. The URL must have unsafe characters escaped and international domain names encoded. See request() for valid options and a description of the response.</p>
<p>The &quot;success&quot; field of the response will be true if the status code is &quot;2XX&quot;.</p> <h3>post_form</h3>
<pre>    $response = $http-&gt;post_form($url, $form_data);
    $response = $http-&gt;post_form($url, $form_data, \%options);
</pre>
<p>This method executes a &quot;POST&quot; request and sends the key/value pairs from a form data hash or array reference to the given URL with a &quot;content-type&quot; of &quot;application/x-www-form-urlencoded&quot;. If data is provided as an array reference, the order is preserved; if provided as a hash reference, the terms are sorted by key for consistency. See documentation for the &quot;www_form_urlencode&quot; method for details on the encoding.</p>
<p>The URL must have unsafe characters escaped and international domain names encoded. See request() for valid options and a description of the response. Any &quot;content-type&quot; header or content in the options hashref will be ignored.</p>
<p>The &quot;success&quot; field of the response will be true if the status code is &quot;2XX&quot;.</p> <h3>mirror</h3>
<pre>    $response = $http-&gt;mirror($url, $file, \%options)
    if ( $response-&gt;{success} ) {
        print &quot;$file is up to date\n&quot;;
    }
</pre>
<p>Executes a &quot;GET&quot; request for the URL and saves the response body to the file name provided. The URL must have unsafe characters escaped and international domain names encoded. If the file already exists, the request will include an &quot;If-Modified-Since&quot; header with the modification timestamp of the file. You may specify a different &quot;If-Modified-Since&quot; header yourself in the &quot;$options-&gt;{headers}&quot; hash.</p>
<p>The &quot;success&quot; field of the response will be true if the status code is &quot;2XX&quot; or if the status code is 304 (unmodified).</p>
<p>If the file was modified and the server response includes a properly formatted &quot;Last-Modified&quot; header, the file modification time will be updated accordingly.</p> <h3>request</h3>
<pre>    $response = $http-&gt;request($method, $url);
    $response = $http-&gt;request($method, $url, \%options);
</pre>
<p>Executes an HTTP request of the given method type ('GET', 'HEAD', 'POST', 'PUT', etc.) on the given URL. The URL must have unsafe characters escaped and international domain names encoded.</p>
<p><b>NOTE</b>: Method names are <b>case-sensitive</b> per the HTTP/1.1 specification. Don't use &quot;get&quot; when you really want &quot;GET&quot;. See &quot;LIMITATIONS&quot; for how this applies to redirection.</p>
<p>If the URL includes a &quot;user:password&quot; stanza, they will be used for Basic-style authorization headers. For example:</p>

<pre>    $http-&gt;request('GET', 'http://Aladdin:open sesame@example.com/');
</pre>
<p>If the &quot;user:password&quot; stanza contains reserved characters, they must be percent-escaped:</p>

<pre>    $http-&gt;request('GET', 'http://john%40example.com:password@example.com/');
</pre>
<p>Caller-supplied &quot;Authorization&quot;, &quot;Cookie&quot; and &quot;Proxy-Authorization&quot; headers are stripped on cross-origin redirects. See &quot;new&quot;'s &quot;allow_credentialed_redirects&quot; attribute to opt out.</p>
<p>A hashref of options may be appended to modify the request.</p>
<p>Valid options are:</p>
<ul> <li>&quot;headers&quot; — A hashref containing headers to include with the request. If the value for a header is an array reference, the header will be output multiple times with each value in the array. These headers over-write any default headers.</li> <li>&quot;content&quot; — A scalar to include as the body of the request OR a code reference that will be called iteratively to produce the body of the request</li> <li>&quot;trailer_callback&quot; — A code reference that will be called if it exists to provide a hashref of trailing headers (only used with chunked transfer-encoding)</li> <li>&quot;data_callback&quot; — A code reference that will be called for each chunks of the response body received.</li> <li>&quot;peer&quot; — Override host resolution and force all connections to go only to a specific peer address, regardless of the URL of the request. This will include any redirections! This options should be used with extreme caution (e.g. debugging or very special circumstances). It can be given as either a scalar or a code reference that will receive the hostname and whose response will be taken as the address.</li>
</ul>
<p>The &quot;Host&quot; header is generated from the URL in accordance with RFC 2616. It is a fatal error to specify &quot;Host&quot; in the &quot;headers&quot; option. Other headers may be ignored or overwritten if necessary for transport compliance.</p>
<p>If the &quot;content&quot; option is a code reference, it will be called iteratively to provide the content body of the request. It should return the empty string or undef when the iterator is exhausted.</p>
<p>If the &quot;content&quot; option is the empty string, no &quot;content-type&quot; or &quot;content-length&quot; headers will be generated.</p>
<p>If the &quot;data_callback&quot; option is provided, it will be called iteratively until the entire response body is received. The first argument will be a string containing a chunk of the response body, the second argument will be the in-progress response hash reference, as described below. (This allows customizing the action of the callback based on the &quot;status&quot; or &quot;headers&quot; received prior to the content body.)</p>
<p>Content data in the request/response is handled as &quot;raw bytes&quot;. Any encoding/decoding (with associated headers) are the responsibility of the caller.</p>
<p>The &quot;request&quot; method returns a hashref containing the response. The hashref will have the following keys:</p>
<ul> <li>&quot;success&quot; — Boolean indicating whether the operation returned a &quot;2XX&quot; status code</li> <li>&quot;url&quot; — URL that provided the response. This is the URL of the request unless there were redirections, in which case it is the last URL queried in a redirection chain</li> <li>&quot;status&quot; — The HTTP status code of the response</li> <li>&quot;reason&quot; — The response phrase returned by the server</li> <li>&quot;content&quot; — The body of the response. If the response does not have any content or if a data callback is provided to consume the response body, this will be the empty string</li> <li>&quot;headers&quot; — A hashref of header fields. All header field names will be normalized to be lower case. If a header is repeated, the value will be an arrayref; it will otherwise be a scalar string containing the value</li> <li>&quot;protocol&quot; - If this field exists, it is the protocol of the response such as HTTP/1.0 or HTTP/1.1</li> <li>&quot;redirects&quot; If this field exists, it is an arrayref of response hash references from redirects in the same order that redirections occurred. If it does not exist, then no redirections occurred.</li>
</ul>
<p>On an error during the execution of the request, the &quot;status&quot; field will contain 599, and the &quot;content&quot; field will contain the text of the error.</p> <h3>www_form_urlencode</h3>
<pre>    $params = $http-&gt;www_form_urlencode( $data );
    $response = $http-&gt;get(&quot;http://example.com/query?$params&quot;);
</pre>
<p>This method converts the key/value pairs from a data hash or array reference into a &quot;x-www-form-urlencoded&quot; string. The keys and values from the data reference will be UTF-8 encoded and escaped per RFC 3986. If a value is an array reference, the key will be repeated with each of the values of the array reference. If data is provided as a hash reference, the key/value pairs in the resulting string will be sorted by key and value for consistent ordering.</p> <h3>can_ssl</h3>
<pre>    $ok         = HTTP::Tiny-&gt;can_ssl;
    ($ok, $why) = HTTP::Tiny-&gt;can_ssl;
    ($ok, $why) = $http-&gt;can_ssl;
</pre>
<p>Indicates if SSL support is available. When called as a class object, it checks for the correct version of Net::SSLeay and IO::Socket::SSL. When called as an object methods, if &quot;SSL_verify&quot; is true or if &quot;SSL_verify_mode&quot; is set in &quot;SSL_options&quot;, it checks that a CA file is available.</p>
<p>In scalar context, returns a boolean indicating if SSL is available. In list context, returns the boolean and a (possibly multi-line) string of errors indicating why SSL isn't available.</p> <h3>connected</h3>
<pre>    $host = $http-&gt;connected;
    ($host, $port) = $http-&gt;connected;
</pre>
<p>Indicates if a connection to a peer is being kept alive, per the &quot;keep_alive&quot; option.</p>
<p>In scalar context, returns the peer host and port, joined with a colon, or &quot;undef&quot; (if no peer is connected). In list context, returns the peer host and port or an empty list (if no peer is connected).</p>
<p><b>Note</b>: This method cannot reliably be used to discover whether the remote host has closed its end of the socket.</p> <h2>TLS/SSL SUPPORT</h2>
<p>Direct &quot;https&quot; connections are supported only if IO::Socket::SSL 1.56 or greater and Net::SSLeay 1.49 or greater are installed. An error will occur if new enough versions of these modules are not installed or if the TLS encryption fails. You can also use HTTP::Tiny::can_ssl() utility function that returns boolean to see if the required modules are installed.</p>
<p>An &quot;https&quot; connection may be made via an &quot;http&quot; proxy that supports the CONNECT command (i.e. RFC 2817). You may not proxy &quot;https&quot; via a proxy that itself requires &quot;https&quot; to communicate.</p>
<p>TLS/SSL provides two distinct capabilities:</p>
<ul> <li>Encrypted communication channel</li> <li>Verification of server identity</li>
</ul>
<p><b>By default, HTTP::Tiny verifies server identity</b>.</p>
<p>This was changed in version 0.083 due to security concerns. The previous default behavior can be enabled by setting $ENV{PERL_HTTP_TINY_SSL_INSECURE_BY_DEFAULT} to 1.</p>
<p>Verification is done by checking that that the TLS/SSL connection has a valid certificate corresponding to the host name of the connection and that the certificate has been verified by a CA. Assuming you trust the CA, this will protect against machine-in-the-middle attacks &lt;http://en.wikipedia.org/wiki/Machine-in-the-middle_attack&gt;.</p>
<p>Certificate verification requires a file or directory containing trusted CA certificates.</p>
<p>IO::Socket::SSL::default_ca() is called to detect the default location of your CA certificates. This also supports the environment variables &quot;SSL_CERT_FILE&quot; and &quot;SSL_CERT_DIR&quot;, and will fail over to Mozilla::CA if no certs are found.</p>
<p>If IO::Socket::SSL::default_ca() is not able to find usable CA certificates, HTTP::Tiny will search several well-known system-specific default locations for a CA certificate file as a last resort:</p>
<ul> <li>/etc/ssl/certs/ca-certificates.crt</li> <li>/etc/pki/tls/certs/ca-bundle.crt</li> <li>/etc/ssl/ca-bundle.pem</li> <li>/etc/openssl/certs/ca-certificates.crt</li> <li>/etc/ssl/cert.pem</li> <li>/usr/local/share/certs/ca-root-nss.crt</li> <li>/etc/pki/tls/cacert.pem</li> <li>/etc/certs/ca-certificates.crt</li>
</ul>
<p>An error will be occur if &quot;verify_SSL&quot; is true and no CA certificate file is available.</p>
<p>If you desire complete control over TLS/SSL connections, the &quot;SSL_options&quot; attribute lets you provide a hash reference that will be passed through to IO::Socket::SSL::start_SSL(), overriding any options set by HTTP::Tiny. For example, to provide your own trusted CA file:</p>

<pre>    SSL_options =&gt; {
        SSL_ca_file =&gt; $file_path,
    }
</pre>
<p>The &quot;SSL_options&quot; attribute could also be used for such things as providing a client certificate for authentication to a server or controlling the choice of cipher used for the TLS/SSL connection. See IO::Socket::SSL documentation for details.</p> <h2>PROXY SUPPORT</h2>
<p>HTTP::Tiny can proxy both &quot;http&quot; and &quot;https&quot; requests. Only Basic proxy authorization is supported and it must be provided as part of the proxy URL: &quot;http://user:pass@proxy.example.com/&quot;.</p>
<p>HTTP::Tiny supports the following proxy environment variables:</p>
<ul> <li>http_proxy or HTTP_PROXY</li> <li>https_proxy or HTTPS_PROXY</li> <li>all_proxy or ALL_PROXY</li>
</ul>
<p>If the &quot;REQUEST_METHOD&quot; environment variable is set, then this might be a CGI process and &quot;HTTP_PROXY&quot; would be set from the &quot;Proxy:&quot; header, which is a security risk. If &quot;REQUEST_METHOD&quot; is set, &quot;HTTP_PROXY&quot; (the upper case variant only) is ignored, but &quot;CGI_HTTP_PROXY&quot; is considered instead.</p>
<p>Tunnelling &quot;https&quot; over an &quot;http&quot; proxy using the CONNECT method is supported. If your proxy uses &quot;https&quot; itself, you can not tunnel &quot;https&quot; over it.</p>
<p>Be warned that proxying an &quot;https&quot; connection opens you to the risk of a man-in-the-middle attack by the proxy server.</p>
<p>The &quot;no_proxy&quot; environment variable is supported in the format of a comma-separated list of domain extensions proxy should not be used for.</p>
<p>Proxy arguments passed to &quot;new&quot; will override their corresponding environment variables.</p> <h2>LIMITATIONS</h2>
<p>HTTP::Tiny is <i>conditionally compliant</i> with the HTTP/1.1 specifications &lt;http://www.w3.org/Protocols/&gt;:</p>
<ul> <li>&quot;Message Syntax and Routing&quot; [RFC7230]</li> <li>&quot;Semantics and Content&quot; [RFC7231]</li> <li>&quot;Conditional Requests&quot; [RFC7232]</li> <li>&quot;Range Requests&quot; [RFC7233]</li> <li>&quot;Caching&quot; [RFC7234]</li> <li>&quot;Authentication&quot; [RFC7235]</li>
</ul>
<p>It attempts to meet all &quot;MUST&quot; requirements of the specification, but does not implement all &quot;SHOULD&quot; requirements. (Note: it was developed against the earlier RFC 2616 specification and may not yet meet the revised RFC 7230-7235 spec.) Additionally, HTTP::Tiny supports the &quot;PATCH&quot; method of RFC 5789.</p>
<p>Some particular limitations of note include:</p>
<ul> <li>HTTP::Tiny focuses on correct transport. Users are responsible for ensuring that user-defined headers and content are compliant with the HTTP/1.1 specification.</li> <li>Users must ensure that URLs are properly escaped for unsafe characters and that international domain names are properly encoded to ASCII. See URI::Escape, URI::_punycode and Net::IDN::Encode.</li> <li>Redirection is very strict against the specification. Redirection is only automatic for response codes 301, 302, 307 and 308 if the request method is 'GET' or 'HEAD'. Response code 303 is always converted into a 'GET' redirection, as mandated by the specification. There is no automatic support for status 305 (&quot;Use proxy&quot;) redirections.</li> <li>There is no provision for delaying a request body using an &quot;Expect&quot; header. Unexpected &quot;1XX&quot; responses are silently ignored as per the specification.</li> <li>Only 'chunked' &quot;Transfer-Encoding&quot; is supported.</li> <li>There is no support for a Request-URI of '*' for the 'OPTIONS' request.</li> <li>Headers mentioned in the RFCs and some other, well-known headers are generated with their canonical case. Other headers are sent in the case provided by the user. Except for control headers (which are sent first), headers are sent in arbitrary order.</li>
</ul>
<p>Despite the limitations listed above, HTTP::Tiny is considered feature-complete. New feature requests should be directed to HTTP::Tiny::UA.</p> <h2>SEE ALSO</h2>
<ul> <li>HTTP::Tiny::UA - Higher level UA features for HTTP::Tiny</li> <li>HTTP::Thin - HTTP::Tiny wrapper with HTTP::Request/HTTP::Response compatibility</li> <li>HTTP::Tiny::Mech - Wrap WWW::Mechanize instance in HTTP::Tiny compatible interface</li> <li>IO::Socket::IP - Required for IPv6 support</li> <li>IO::Socket::SSL - Required for SSL support</li> <li>LWP::UserAgent - If HTTP::Tiny isn't enough for you, this is the &quot;standard&quot; way to do things</li> <li>Net::SSLeay - Required for SSL support</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/Perl-Toolchain-Gang/HTTP-Tiny/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/Perl-Toolchain-Gang/HTTP-Tiny&gt;</p>

<pre>  git clone https://github.com/Perl-Toolchain-Gang/HTTP-Tiny.git
</pre> <h2>AUTHORS</h2>
<ul> <li>Christian Hansen &lt;chansen@cpan.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Alan Gardner &lt;gardner@pythian.com&gt;</li> <li>Alessandro Ghedini &lt;al3xbio@gmail.com&gt;</li> <li>A. Sinan Unur &lt;nanis@cpan.org&gt;</li> <li>Brad Gilbert &lt;bgills@cpan.org&gt;</li> <li>brian m. carlson &lt;sandals@crustytoothpaste.net&gt;</li> <li>Chris Nehren &lt;apeiron@cpan.org&gt;</li> <li>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</li> <li>Claes Jakobsson &lt;claes@surfar.nu&gt;</li> <li>Clinton Gormley &lt;clint@traveljury.com&gt;</li> <li>Craig A. Berry &lt;craigberry@mac.com&gt;</li> <li>Dan &lt;grinnz@gmail.com&gt;</li> <li>David Golden &lt;xdg@xdg.me&gt;</li> <li>David Mitchell &lt;davem@iabyn.com&gt;</li> <li>Dean Pearce &lt;pearce@pythian.com&gt;</li> <li>Edward Zborowski &lt;ed@rubensteintech.com&gt;</li> <li>Felipe Gasper &lt;felipe@felipegasper.com&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Greg Kennedy &lt;kennedy.greg@gmail.com&gt;</li> <li>James E Keenan &lt;jkeenan@cpan.org&gt;</li> <li>James Raspass &lt;jraspass@gmail.com&gt;</li> <li>Jeremy Mates &lt;jmates@cpan.org&gt;</li> <li>Jess Robinson &lt;castaway@desert-island.me.uk&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Lukas Eklund &lt;leklund@gmail.com&gt;</li> <li>Martin J. Evans &lt;mjegh@ntlworld.com&gt;</li> <li>Martin-Louis Bright &lt;mlbright@gmail.com&gt;</li> <li>Matthew Horsfall &lt;wolfsage@gmail.com&gt;</li> <li>Michael R. Davis &lt;mrdvt92@users.noreply.github.com&gt;</li> <li>Michael Stevens &lt;michael.stevens@dianomi.com&gt;</li> <li>Mike Doherty &lt;doherty@cpan.org&gt;</li> <li>Nicolas Rochelemagne &lt;rochelemagne@cpanel.net&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Petr Písař &lt;ppisar@redhat.com&gt;</li> <li>Philippe Bruhat (BooK) &lt;book@cpan.org&gt;</li> <li>Rob Mueller &lt;robm@fastmailteam.com&gt;</li> <li>sanjay-cpu &lt;snjkmr32@gmail.com&gt;</li> <li>Serguei Trouchelle &lt;stro@cpan.org&gt;</li> <li>Shoichi Kaji &lt;skaji@cpan.org&gt;</li> <li>SkyMarshal &lt;skymarshal1729@gmail.com&gt;</li> <li>Sören Kornetzki &lt;soeren.kornetzki@delti.com&gt;</li> <li>Steve Grazzini &lt;steve.grazzini@grantstreet.com&gt;</li> <li>Stig Palmquist &lt;git@stig.io&gt;</li> <li>Syohei YOSHIDA &lt;syohex@gmail.com&gt;</li> <li>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</li> <li>Tom Hukins &lt;tom@eborcom.com&gt;</li> <li>Tony Cook &lt;tony@develop-help.com&gt;</li> <li>Xavier Guimard &lt;yadd@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Christian Hansen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
