---
title: "AnyEvent::HTTP(3)"
name: "anyevent-http"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-http/"
description: "AnyEvent::HTTP – simple but non-blocking HTTP/HTTPS client"
---

<p>AnyEvent::HTTP – simple but non-blocking HTTP/HTTPS client</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::HTTP;
   http_get "http://www.nethype.de/", sub { print $_[1] };
   # ... do something else here</code></pre><h2>DESCRIPTION</h2>
<p>This module is an AnyEvent user, you need to make sure that you use and run a supported event loop.</p>
<p>This module implements a simple, stateless and non-blocking HTTP client. It supports GET, POST and other request methods, cookies and more, all on a very low level. It can follow redirects, supports proxies, and automatically limits the number of connections to the values specified in the RFC.</p>
<p>It should generally be a &quot;good client&quot; that is enough for most HTTP tasks. Simple tasks should be simple, but complex tasks should still be possible as the user retains control over request and response headers.</p>
<p>The caller is responsible for authentication management, cookies (if the simplistic implementation in this module doesn't suffice), referer and other high-level protocol details for which this module offers only limited support.</p> <h3>METHODS</h3>
<dl> 
<dt>http_get $url, key =&gt; value..., $cb-&gt;($data, $headers)</dt> 
<dd>Executes an HTTP-GET request. See the http_request function for details on additional parameters and the return value.</dd> 
<dt>http_head $url, key =&gt; value..., $cb-&gt;($data, $headers)</dt> 
<dd>Executes an HTTP-HEAD request. See the http_request function for details on additional parameters and the return value.</dd> 
<dt>http_post $url, $body, key =&gt; value..., $cb-&gt;($data, $headers)</dt> 
<dd>Executes an HTTP-POST request with a request body of $body. See the http_request function for details on additional parameters and the return value.</dd> 
<dt>http_request $method =&gt; $url, key =&gt; value..., $cb-&gt;($data, $headers)</dt> 
<dd>Executes a HTTP request of type $method (e.g. &quot;GET&quot;, &quot;POST&quot;). The URL must be an absolute http or https URL. <p>When called in void context, nothing is returned. In other contexts, &quot;http_request&quot; returns a &quot;cancellation guard&quot; - you have to keep the object at least alive until the callback get called. If the object gets destroyed before the callback is called, the request will be cancelled.</p> <p>The callback will be called with the response body data as first argument (or &quot;undef&quot; if an error occurred), and a hash-ref with response headers (and trailers) as second argument.</p> <p>All the headers in that hash are lowercased. In addition to the response headers, the &quot;pseudo-headers&quot; (uppercase to avoid clashing with possible response headers) &quot;HTTPVersion&quot;, &quot;Status&quot; and &quot;Reason&quot; contain the three parts of the HTTP Status-Line of the same name. If an error occurs during the body phase of a request, then the original &quot;Status&quot; and &quot;Reason&quot; values from the header are available as &quot;OrigStatus&quot; and &quot;OrigReason&quot;.</p> <p>The pseudo-header &quot;URL&quot; contains the actual URL (which can differ from the requested URL when following redirects - for example, you might get an error that your URL scheme is not supported even though your URL is a valid http URL because it redirected to an ftp URL, in which case you can look at the URL pseudo header).</p> <p>The pseudo-header &quot;Redirect&quot; only exists when the request was a result of an internal redirect. In that case it is an array reference with the &quot;($data, $headers)&quot; from the redirect response. Note that this response could in turn be the result of a redirect itself, and &quot;$headers-&gt;{Redirect}[1]{Redirect}&quot; will then contain the original response, and so on.</p> <p>If the server sends a header multiple times, then their contents will be joined together with a comma (&quot;,&quot;), as per the HTTP spec.</p> <p>If an internal error occurs, such as not being able to resolve a hostname, then $data will be &quot;undef&quot;, &quot;$headers-&gt;{Status}&quot; will be 590-599 and the &quot;Reason&quot; pseudo-header will contain an error message. Currently the following status codes are used:</p> </dd>
</dl> <dl> 
<dt>595 - errors during connection establishment, proxy handshake.</dt> 
 
<dt>596 - errors during TLS negotiation, request sending and header processing.</dt> 
 
<dt>597 - errors during body receiving or processing.</dt> 
 
<dt>598 - user aborted request via &quot;on_header&quot; or &quot;on_body&quot;.</dt> 
 
<dt>599 - other, usually nonretryable, errors (garbled URL etc.).</dt> 

</dl> <p>A typical callback might look like this:</p>

<pre>   sub {
      my ($body, $hdr) = @_;
      if ($hdr-&gt;{Status} =~ /^2/) {
         ... everything should be ok
      } else {
         print &quot;error, $hdr-&gt;{Status} $hdr-&gt;{Reason}\n&quot;;
      }
   }
</pre>
<p>Additional parameters are key-value pairs, and are fully optional. They include:</p>
<dl> 
<dt>recurse =&gt; $count (default: $MAX_RECURSE)</dt> 
<dd>Whether to recurse requests or not, e.g. on redirects, authentication and other retries and so on, and how often to do so. <p>Only redirects to http and https URLs are supported. While most common redirection forms are handled entirely within this module, some require the use of the optional URI module. If it is required but missing, then the request will fail with an error.</p> </dd> 
<dt>headers =&gt; hashref</dt> 
<dd>The request headers to use. Currently, &quot;http_request&quot; may provide its own &quot;Host:&quot;, &quot;Content-Length:&quot;, &quot;Connection:&quot; and &quot;Cookie:&quot; headers and will provide defaults at least for &quot;TE:&quot;, &quot;Referer:&quot; and &quot;User-Agent:&quot; (this can be suppressed by using &quot;undef&quot; for these headers in which case they won't be sent at all). <p>You really should provide your own &quot;User-Agent:&quot; header value that is appropriate for your program - I wouldn't be surprised if the default AnyEvent string gets blocked by webservers sooner or later.</p> <p>Also, make sure that your headers names and values do not contain any embedded newlines.</p> </dd> 
<dt>timeout =&gt; $seconds</dt> 
<dd>The time-out to use for various stages - each connect attempt will reset the timeout, as will read or write activity, i.e. this is not an overall timeout. <p>Default timeout is 5 minutes.</p> </dd> 
<dt>proxy =&gt; [$host, $port[, $scheme]] or undef</dt> 
<dd>Use the given http proxy for all requests, or no proxy if &quot;undef&quot; is used. <p>$scheme must be either missing or must be &quot;http&quot; for HTTP.</p> <p>If not specified, then the default proxy is used (see &quot;AnyEvent::HTTP::set_proxy&quot;).</p> <p>Currently, if your proxy requires authorization, you have to specify an appropriate &quot;Proxy-Authorization&quot; header in every request.</p> <p>Note that this module will prefer an existing persistent connection, even if that connection was made using another proxy. If you need to ensure that a new connection is made in this case, you can either force &quot;persistent&quot; to false or e.g. use the proxy address in your &quot;sessionid&quot;.</p> </dd> 
<dt>body =&gt; $string</dt> 
<dd>The request body, usually empty. Will be sent as-is (future versions of this module might offer more options).</dd> 
<dt>cookie_jar =&gt; $hash_ref</dt> 
<dd>Passing this parameter enables (simplified) cookie-processing, loosely based on the original netscape specification. <p>The $hash_ref must be an (initially empty) hash reference which will get updated automatically. It is possible to save the cookie jar to persistent storage with something like JSON or Storable - see the &quot;AnyEvent::HTTP::cookie_jar_expire&quot; function if you wish to remove expired or session-only cookies, and also for documentation on the format of the cookie jar.</p> <p>Note that this cookie implementation is not meant to be complete. If you want complete cookie management you have to do that on your own. &quot;cookie_jar&quot; is meant as a quick fix to get most cookie-using sites working. Cookies are a privacy disaster, do not use them unless required to.</p> <p>When cookie processing is enabled, the &quot;Cookie:&quot; and &quot;Set-Cookie:&quot; headers will be set and handled by this module, otherwise they will be left untouched.</p> </dd> 
<dt>tls_ctx =&gt; $scheme | $tls_ctx</dt> 
<dd>Specifies the AnyEvent::TLS context to be used for https connections. This parameter follows the same rules as the &quot;tls_ctx&quot; parameter to AnyEvent::Handle, but additionally, the two strings &quot;low&quot; or &quot;high&quot; can be specified, which give you a predefined low-security (no verification, highest compatibility) and high-security (CA and common-name verification) TLS context. <p>The default for this option is &quot;low&quot;, which could be interpreted as &quot;give me the page, no matter what&quot;.</p> <p>See also the &quot;sessionid&quot; parameter.</p> </dd> 
<dt>sessionid =&gt; $string</dt> 
<dd>The module might reuse connections to the same host internally (regardless of other settings, such as &quot;tcp_connect&quot; or &quot;proxy&quot;). Sometimes (e.g. when using TLS or a specfic proxy), you do not want to reuse connections from other sessions. This can be achieved by setting this parameter to some unique ID (such as the address of an object storing your state data or the TLS context, or the proxy IP) - only connections using the same unique ID will be reused.</dd> 
<dt>on_prepare =&gt; $callback-&gt;($fh)</dt> 
<dd>In rare cases you need to &quot;tune&quot; the socket before it is used to connect (for example, to bind it on a given IP address). This parameter overrides the prepare callback passed to &quot;AnyEvent::Socket::tcp_connect&quot; and behaves exactly the same way (e.g. it has to provide a timeout). See the description for the $prepare_cb argument of &quot;AnyEvent::Socket::tcp_connect&quot; for details.</dd> 
<dt>tcp_connect =&gt; $callback-&gt;($host, $service, $connect_cb, $prepare_cb)</dt> 
<dd>In even rarer cases you want total control over how AnyEvent::HTTP establishes connections. Normally it uses AnyEvent::Socket::tcp_connect to do this, but you can provide your own &quot;tcp_connect&quot; function - obviously, it has to follow the same calling conventions, except that it may always return a connection guard object. <p>The connections made by this hook will be treated as equivalent to connections made the built-in way, specifically, they will be put into and taken from the persistent connection cache. If your $tcp_connect function is incompatible with this kind of re-use, consider switching off &quot;persistent&quot; connections and/or providing a &quot;sessionid&quot; identifier.</p> <p>There are probably lots of weird uses for this function, starting from tracing the hosts &quot;http_request&quot; actually tries to connect, to (inexact but fast) host =&gt; IP address caching or even socks protocol support.</p> </dd> 
<dt>on_header =&gt; $callback-&gt;($headers)</dt> 
<dd>When specified, this callback will be called with the header hash as soon as headers have been successfully received from the remote server (not on locally-generated errors). <p>It has to return either true (in which case AnyEvent::HTTP will continue), or false, in which case AnyEvent::HTTP will cancel the download (and call the finish callback with an error code of 598).</p> <p>This callback is useful, among other things, to quickly reject unwanted content, which, if it is supposed to be rare, can be faster than first doing a &quot;HEAD&quot; request.</p> <p>The downside is that cancelling the request makes it impossible to re-use the connection. Also, the &quot;on_header&quot; callback will not receive any trailer (headers sent after the response body).</p> <p>Example: cancel the request unless the content-type is &quot;text/html&quot;.</p>  <pre>   on_header =&gt; sub {
      $_[0]{&quot;content-type&quot;} =~ /^text\/html\s*(?:;|$)/
   },
    </pre> </dd> 
<dt>on_body =&gt; $callback-&gt;($partial_body, $headers)</dt> 
<dd>When specified, all body data will be passed to this callback instead of to the completion callback. The completion callback will get the empty string instead of the body data. <p>It has to return either true (in which case AnyEvent::HTTP will continue), or false, in which case AnyEvent::HTTP will cancel the download (and call the completion callback with an error code of 598).</p> <p>The downside to cancelling the request is that it makes it impossible to re-use the connection.</p> <p>This callback is useful when the data is too large to be held in memory (so the callback writes it to a file) or when only some information should be extracted, or when the body should be processed incrementally.</p> <p>It is usually preferred over doing your own body handling via &quot;want_body_handle&quot;, but in case of streaming APIs, where HTTP is only used to create a connection, &quot;want_body_handle&quot; is the better alternative, as it allows you to install your own event handler, reducing resource usage.</p> </dd> 
<dt>want_body_handle =&gt; $enable</dt> 
<dd>When enabled (default is disabled), the behaviour of AnyEvent::HTTP changes considerably: after parsing the headers, and instead of downloading the body (if any), the completion callback will be called. Instead of the $body argument containing the body data, the callback will receive the AnyEvent::Handle object associated with the connection. In error cases, &quot;undef&quot; will be passed. When there is no body (e.g. status 304), the empty string will be passed. <p>The handle object might or might not be in TLS mode, might be connected to a proxy, be a persistent connection, use chunked transfer encoding etc., and configured in unspecified ways. The user is responsible for this handle (it will not be used by this module anymore).</p> <p>This is useful with some push-type services, where, after the initial headers, an interactive protocol is used (typical example would be the push-style twitter API which starts a JSON/XML stream).</p> <p>If you think you need this, first have a look at &quot;on_body&quot;, to see if that doesn't solve your problem in a better way.</p> </dd> 
<dt>persistent =&gt; $boolean</dt> 
<dd>Try to create/reuse a persistent connection. When this flag is set (default: true for idempotent requests, false for all others), then &quot;http_request&quot; tries to re-use an existing (previously-created) persistent connection to same host (i.e. identical URL scheme, hostname, port and sessionid) and, failing that, tries to create a new one. <p>Requests failing in certain ways will be automatically retried once, which is dangerous for non-idempotent requests, which is why it defaults to off for them. The reason for this is because the bozos who designed HTTP/1.1 made it impossible to distinguish between a fatal error and a normal connection timeout, so you never know whether there was a problem with your request or not.</p> <p>When reusing an existent connection, many parameters (such as TLS context) will be ignored. See the &quot;sessionid&quot; parameter for a workaround.</p> </dd> 
<dt>keepalive =&gt; $boolean</dt> 
<dd>Only used when &quot;persistent&quot; is also true. This parameter decides whether &quot;http_request&quot; tries to handshake a HTTP/1.0-style keep-alive connection (as opposed to only a HTTP/1.1 persistent connection). <p>The default is true, except when using a proxy, in which case it defaults to false, as HTTP/1.0 proxies cannot support this in a meaningful way.</p> </dd> 
<dt>handle_params =&gt; { key =&gt; value ... }</dt> 
<dd>The key-value pairs in this hash will be passed to any AnyEvent::Handle constructor that is called - not all requests will create a handle, and sometimes more than one is created, so this parameter is only good for setting hints. <p>Example: set the maximum read size to 4096, to potentially conserve memory at the cost of speed.</p>  <pre>   handle_params =&gt; {
      max_read_size =&gt; 4096,
   },
    </pre> </dd>
</dl> <p>Example: do a simple HTTP GET request for http://www.nethype.de/ and print the response body.</p>

<pre>   http_request GET =&gt; &quot;http://www.nethype.de/&quot;, sub {
      my ($body, $hdr) = @_;
      print &quot;$body\n&quot;;
   };
</pre>
<p>Example: do a HTTP HEAD request on https://www.google.com/, use a timeout of 30 seconds.</p>

<pre>   http_request
      HEAD    =&gt; &quot;https://www.google.com&quot;,
      headers =&gt; { &quot;user-agent&quot; =&gt; &quot;MySearchClient 1.0&quot; },
      timeout =&gt; 30,
      sub {
         my ($body, $hdr) = @_;
         use Data::Dumper;
         print Dumper $hdr;
      }
   ;
</pre>
<p>Example: do another simple HTTP GET request, but immediately try to cancel it.</p>

<pre>   my $request = http_request GET =&gt; &quot;http://www.nethype.de/&quot;, sub {
      my ($body, $hdr) = @_;
      print &quot;$body\n&quot;;
   };
   undef $request;
</pre> <h3>DNS CACHING</h3>
<p>AnyEvent::HTTP uses the AnyEvent::Socket::tcp_connect function for the actual connection, which in turn uses AnyEvent::DNS to resolve hostnames. The latter is a simple stub resolver and does no caching on its own. If you want DNS caching, you currently have to provide your own default resolver (by storing a suitable resolver object in $AnyEvent::DNS::RESOLVER) or your own &quot;tcp_connect&quot; callback.</p> <h3>GLOBAL FUNCTIONS AND VARIABLES</h3>
<dl> 
<dt>AnyEvent::HTTP::set_proxy &quot;proxy-url&quot;</dt> 
<dd>Sets the default proxy server to use. The proxy-url must begin with a string of the form &quot;http://host:port&quot;, croaks otherwise. <p>To clear an already-set proxy, use &quot;undef&quot;.</p> <p>When AnyEvent::HTTP is loaded for the first time it will query the default proxy from the operating system, currently by looking at &quot;$ENV{http_proxy&quot;}.</p> </dd> 
<dt>AnyEvent::HTTP::cookie_jar_expire $jar[, $session_end]</dt> 
<dd>Remove all cookies from the cookie jar that have been expired. If $session_end is given and true, then additionally remove all session cookies. <p>You should call this function (with a true $session_end) before you save cookies to disk, and you should call this function after loading them again. If you have a long-running program you can additionally call this function from time to time.</p> <p>A cookie jar is initially an empty hash-reference that is managed by this module. Its format is subject to change, but currently it is as follows:</p> <p>The key &quot;version&quot; has to contain 2, otherwise the hash gets cleared. All other keys are hostnames or IP addresses pointing to hash-references. The key for these inner hash references is the server path for which this cookie is meant, and the values are again hash-references. Each key of those hash-references is a cookie name, and the value, you guessed it, is another hash-reference, this time with the key-value pairs from the cookie, except for &quot;expires&quot; and &quot;max-age&quot;, which have been replaced by a &quot;_expires&quot; key that contains the cookie expiry timestamp. Session cookies are indicated by not having an &quot;_expires&quot; key.</p> <p>Here is an example of a cookie jar with a single cookie, so you have a chance of understanding the above paragraph:</p>  <pre>   {
      version    =&gt; 2,
      &quot;10.0.0.1&quot; =&gt; {
         &quot;/&quot; =&gt; {
            &quot;mythweb_id&quot; =&gt; {
              _expires =&gt; 1293917923,
              value    =&gt; &quot;ooRung9dThee3ooyXooM1Ohm&quot;,
            },
         },
      },
   }
    </pre> </dd> 
<dt>$date = AnyEvent::HTTP::format_date $timestamp</dt> 
<dd>Takes a POSIX timestamp (seconds since the epoch) and formats it as a HTTP Date (RFC 2616).</dd> 
<dt>$timestamp = AnyEvent::HTTP::parse_date $date</dt> 
<dd>Takes a HTTP Date (RFC 2616) or a Cookie date (netscape cookie spec) or a bunch of minor variations of those, and returns the corresponding POSIX timestamp, or &quot;undef&quot; if the date cannot be parsed.</dd> 
<dt>$AnyEvent::HTTP::MAX_RECURSE</dt> 
<dd>The default value for the &quot;recurse&quot; request parameter (default: 10).</dd> 
<dt>$AnyEvent::HTTP::TIMEOUT</dt> 
<dd>The default timeout for connection operations (default: 300).</dd> 
<dt>$AnyEvent::HTTP::USERAGENT</dt> 
<dd>The default value for the &quot;User-Agent&quot; header (the default is &quot;Mozilla/5.0 (compatible; U; AnyEvent-HTTP/$VERSION; +http://software.schmorp.de/pkg/AnyEvent)&quot;).</dd> 
<dt>$AnyEvent::HTTP::MAX_PER_HOST</dt> 
<dd>The maximum number of concurrent connections to the same host (identified by the hostname). If the limit is exceeded, then additional requests are queued until previous connections are closed. Both persistent and non-persistent connections are counted in this limit. <p>The default value for this is 4, and it is highly advisable to not increase it much.</p> <p>For comparison: the RFC's recommend 4 non-persistent or 2 persistent connections, older browsers used 2, newer ones (such as firefox 3) typically use 6, and Opera uses 8 because like, they have the fastest browser and give a shit for everybody else on the planet.</p> </dd> 
<dt>$AnyEvent::HTTP::PERSISTENT_TIMEOUT</dt> 
<dd>The time after which idle persistent connections get closed by AnyEvent::HTTP (default: 3).</dd> 
<dt>$AnyEvent::HTTP::ACTIVE</dt> 
<dd>The number of active connections. This is not the number of currently running requests, but the number of currently open and non-idle TCP connections. This number can be useful for load-leveling.</dd>
</dl> <h3>SHOWCASE</h3>
<p>This section contains some more elaborate &quot;real-world&quot; examples or code snippets.</p> <h3>HTTP/1.1 FILE DOWNLOAD</h3>
<p>Downloading files with HTTP can be quite tricky, especially when something goes wrong and you want to resume.</p>
<p>Here is a function that initiates and resumes a download. It uses the last modified time to check for file content changes, and works with many HTTP/1.0 servers as well, and usually falls back to a complete re-download on older servers.</p>
<p>It calls the completion callback with either &quot;undef&quot;, which means a nonretryable error occurred, 0 when the download was partial and should be retried, and 1 if it was successful.</p>

<pre>   use AnyEvent::HTTP;
   sub download($$$) {
      my ($url, $file, $cb) = @_;
      open my $fh, &quot;+&lt;&quot;, $file
         or die &quot;$file: $!&quot;;
      my %hdr;
      my $ofs = 0;
      if (stat $fh and -s _) {
         $ofs = -s _;
         warn &quot;-s is &quot;, $ofs;
         $hdr{&quot;if-unmodified-since&quot;} = AnyEvent::HTTP::format_date +(stat _)[9];
         $hdr{&quot;range&quot;} = &quot;bytes=$ofs-&quot;;
      }
      http_get $url,
         headers   =&gt; \%hdr,
         on_header =&gt; sub {
            my ($hdr) = @_;
            if ($hdr-&gt;{Status} == 200 &amp;&amp; $ofs) {
               # resume failed
               truncate $fh, $ofs = 0;
            }
            sysseek $fh, $ofs, 0;
            1
         },
         on_body   =&gt; sub {
            my ($data, $hdr) = @_;
            if ($hdr-&gt;{Status} =~ /^2/) {
               length $data == syswrite $fh, $data
                  or return; # abort on write errors
            }
            1
         },
         sub {
            my (undef, $hdr) = @_;
            my $status = $hdr-&gt;{Status};
            if (my $time = AnyEvent::HTTP::parse_date $hdr-&gt;{&quot;last-modified&quot;}) {
               utime $time, $time, $fh;
            }
            if ($status == 200 || $status == 206 || $status == 416) {
               # download ok || resume ok || file already fully downloaded
               $cb-&gt;(1, $hdr);
            } elsif ($status == 412) {
               # file has changed while resuming, delete and retry
               unlink $file;
               $cb-&gt;(0, $hdr);
            } elsif ($status == 500 or $status == 503 or $status =~ /^59/) {
               # retry later
               $cb-&gt;(0, $hdr);
            } else {
               $cb-&gt;(undef, $hdr);
            }
         }
      ;
   }
   download &quot;http://server/somelargefile&quot;, &quot;/tmp/somelargefile&quot;, sub {
      if ($_[0]) {
         print &quot;OK!\n&quot;;
      } elsif (defined $_[0]) {
         print &quot;please retry later\n&quot;;
      } else {
         print &quot;ERROR\n&quot;;
      }
   };
</pre>
<p><i>SOCKS PROXIES</i></p>
<p>Socks proxies are not directly supported by AnyEvent::HTTP. You can compile your perl to support socks, or use an external program such as <i>socksify</i> (dante) or <i>tsocks</i> to make your program use a socks proxy transparently.</p>
<p>Alternatively, for AnyEvent::HTTP only, you can use your own &quot;tcp_connect&quot; function that does the proxy handshake - here is an example that works with socks4a proxies:</p>

<pre>   use Errno;
   use AnyEvent::Util;
   use AnyEvent::Socket;
   use AnyEvent::Handle;
   # host, port and username of/for your socks4a proxy
   my $socks_host = &quot;10.0.0.23&quot;;
   my $socks_port = 9050;
   my $socks_user = &quot;&quot;;
   sub socks4a_connect {
      my ($host, $port, $connect_cb, $prepare_cb) = @_;
      my $hdl = new AnyEvent::Handle
         connect    =&gt; [$socks_host, $socks_port],
         on_prepare =&gt; sub { $prepare_cb-&gt;($_[0]{fh}) },
         on_error   =&gt; sub { $connect_cb-&gt;() },
      ;
      $hdl-&gt;push_write (pack &quot;CCnNZ*Z*&quot;, 4, 1, $port, 1, $socks_user, $host);
      $hdl-&gt;push_read (chunk =&gt; 8, sub {
         my ($hdl, $chunk) = @_;
         my ($status, $port, $ipn) = unpack &quot;xCna4&quot;, $chunk;
         if ($status == 0x5a) {
            $connect_cb-&gt;($hdl-&gt;{fh}, (format_address $ipn) . &quot;:$port&quot;);
         } else {
            $! = Errno::ENXIO; $connect_cb-&gt;();
         }
      });
      $hdl
   }
</pre>
<p>Use &quot;socks4a_connect&quot; instead of &quot;tcp_connect&quot; when doing &quot;http_request&quot;s, possibly after switching off other proxy types:</p>

<pre>   AnyEvent::HTTP::set_proxy undef; # usually you do not want other proxies
   http_get 'http://www.google.com', tcp_connect =&gt; \&amp;socks4a_connect, sub {
      my ($data, $headers) = @_;
      ...
   };
</pre> <h2>SEE ALSO</h2>
<p>AnyEvent.</p> <h2>AUTHOR</h2>
<pre>   Marc Lehmann &lt;schmorp@schmorp.de&gt;
   http://home.schmorp.de/
</pre>
<p>With many thanks to Дмитрий Шалашов, who provided countless testcases and bugreports.</p>
