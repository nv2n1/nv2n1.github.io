---
title: "Net::Async::HTTP(3)"
name: "net-async-http"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-http/"
description: "\"Net::Async::HTTP\" – use HTTP with \"IO::Async\""
---

<p>&quot;Net::Async::HTTP&quot; – use HTTP with &quot;IO::Async&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>   use Future::AsyncAwait;
   use IO::Async::Loop;
   use Net::Async::HTTP;
   use URI;
   my $loop = IO::Async::Loop-&gt;new();
   my $http = Net::Async::HTTP-&gt;new();
   $loop-&gt;add( $http );
   my $response = await $http-&gt;do_request(
      uri =&gt; URI-&gt;new( "http://www.cpan.org/" ),
   );
   print "Front page of http://www.cpan.org/ is:\n";
   print $response-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This object class implements an asynchronous HTTP user agent. It sends requests to servers, returning Future instances to yield responses when they are received. The object supports multiple concurrent connections to servers, and allows multiple requests in the pipeline to any one connection. Normally, only one such object will be needed per program to support any number of requests.</p>
<p>As well as using futures the module also supports a callback-based interface.</p>
<p>This module optionally supports SSL connections, if IO::Async::SSL is installed. If so, SSL can be requested either by passing a URI with the &quot;https&quot; scheme, or by passing a true value as the &quot;SSL&quot; parameter.</p> <h3>Connection Pooling</h3>
<p>There are three ways in which connections to HTTP server hosts are managed by this object, controlled by the value of &quot;max_connections_per_host&quot;. This controls when new connections are established to servers, as compared to waiting for existing connections to be free, as new requests are made to them.</p>
<p>They are:</p>
<dl> 
<dt>max_connections_per_host = 1</dt> 
<dd>This is the default setting. In this mode, there will be one connection per host on which there are active or pending requests. If new requests are made while an existing one is outstanding, they will be queued to wait for it. <p>If pipelining is active on the connection (because both the &quot;pipeline&quot; option is true and the connection is known to be an HTTP/1.1 server), then requests will be pipelined into the connection awaiting their response. If not, they will be queued awaiting a response to the previous before sending the next.</p> </dd> 
<dt>max_connections_per_host &gt; 1</dt> 
<dd>In this mode, there can be more than one connection per host. If a new request is made, it will try to re-use idle connections if there are any, or if they are all busy it will create a new connection to the host, up to the configured limit.</dd> 
<dt>max_connections_per_host = 0</dt> 
<dd>In this mode, there is no upper limit to the number of connections per host. Every new request will try to reuse an idle connection, or else create a new one if all the existing ones are busy.</dd>
</dl>
<p>These modes all apply per hostname / server port pair; they do not affect the behaviour of connections made to differing hostnames, or differing ports on the same hostname.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p> <h3>user_agent =&gt; STRING</h3>
<p>A string to set in the &quot;User-Agent&quot; HTTP header. If not supplied, one will be constructed that declares &quot;Net::Async::HTTP&quot; and the version number.</p> <h3>headers =&gt; ARRAY or HASH</h3>
<p><i>Since version 0.45.</i></p>
<p>A set of extra headers to apply to every outgoing request. May be specified either as an even-sized array containing key/value pairs, or a hash.</p>
<p>Individual header values may be added or changed without replacing the entire set by using the configure method and passing a key called &quot;+headers&quot;:</p>

<pre>   $http-&gt;configure( +headers =&gt; { One_More =&gt; &quot;Key&quot; } );
</pre> <h3>max_redirects =&gt; INT</h3>
<p>Optional. How many levels of redirection to follow. If not supplied, will default to 3. Give 0 to disable redirection entirely.</p> <h3>max_in_flight =&gt; INT</h3>
<p>Optional. The maximum number of in-flight requests to allow per host when pipelining is enabled and supported on that host. If more requests are made over this limit they will be queued internally by the object and not sent to the server until responses are received. If not supplied, will default to 4. Give 0 to disable the limit entirely.</p> <h3>max_connections_per_host =&gt; INT</h3>
<p>Optional. Controls the maximum number of connections per hostname/server port pair, before requests will be queued awaiting one to be free. Give 0 to disable the limit entirely. See also the &quot;Connection Pooling&quot; section documented above.</p>
<p>Currently, if not supplied it will default to 1. However, it has been found in practice that most programs will raise this limit to something higher, perhaps 3 or 4. Therefore, a future version of this module may set a higher value.</p>
<p>To test if your application will handle this correctly, you can set a different default by setting an environment variable:</p>

<pre>   $ NET_ASYNC_HTTP_MAXCONNS=3 perl ...
</pre> <h3>timeout =&gt; NUM</h3>
<p>Optional. How long in seconds to wait before giving up on a request. If not supplied then no default will be applied, and no timeout will take place.</p> <h3>stall_timeout =&gt; NUM</h3>
<p>Optional. How long in seconds to wait after each write or read of data on a socket, before giving up on a request. This may be more useful than &quot;timeout&quot; on large-file operations, as it will not time out provided that regular progress is still being made.</p> <h3>proxy_host =&gt; STRING</h3> <h3>proxy_port =&gt; INT</h3>
<p><i>Since version 0.10.</i></p> <h3>proxy_path =&gt; PATH</h3>
<p><i>Since version 0.49.</i></p>
<p>Optional. Default values to apply to each &quot;request&quot; method.</p> <h3>cookie_jar =&gt; HTTP::Cookies</h3>
<p>Optional. A reference to a HTTP::Cookies object. Will be used to set cookies in requests and store them from responses.</p> <h3>pipeline =&gt; BOOL</h3>
<p>Optional. If false, disables HTTP/1.1-style request pipelining.</p> <h3>close_after_request =&gt; BOOL</h3>
<p><i>Since version 0.45.</i></p>
<p>Optional. If true, will set the &quot;Connection: close&quot; header on outgoing requests and disable pipelining, thus making every request use a new connection.</p> <h3>family =&gt; INT</h3> <h3>local_host =&gt; STRING</h3> <h3>local_port =&gt; INT</h3> <h3>local_addrs =&gt; ARRAY</h3> <h3>local_addr =&gt; HASH or ARRAY</h3>
<p>Optional. Parameters to pass on to the &quot;connect&quot; method used to connect sockets to HTTP servers. Sets the socket family and local socket address to bind() to. For more detail, see the documentation in IO::Async::Connector.</p> <h3>fail_on_error =&gt; BOOL</h3>
<p>Optional. Affects the behaviour of response handling when a &quot;4xx&quot; or &quot;5xx&quot; response code is received. When false, these responses will be processed as other responses and yielded as the result of the future, or passed to the &quot;on_response&quot; callback. When true, such an error response causes the future to fail, or the &quot;on_error&quot; callback to be invoked.</p>
<p>The HTTP response and request objects will be passed as well as the code and message, and the failure name will be &quot;http&quot;.</p>

<pre>   ( $code_message, &quot;http&quot;, $response, $request ) = $f-&gt;failure
   $on_error-&gt;( &quot;$code $message&quot;, $response, $request )
</pre> <h3>read_len =&gt; INT</h3> <h3>write_len =&gt; INT</h3>
<p>Optional. Used to set the reading and writing buffer lengths on the underlying &quot;IO::Async::Stream&quot; objects that represent connections to the server. If not define, a default of 64 KiB will be used.</p> <h3>ip_tos =&gt; INT or STRING</h3>
<p>Optional. Used to set the &quot;IP_TOS&quot; socket option on client sockets. If given, should either be a &quot;IPTOS_*&quot; constant, or one of the string names &quot;lowdelay&quot;, &quot;throughput&quot;, &quot;reliability&quot; or &quot;mincost&quot;. If undefined or left absent, no option will be set.</p> <h3>decode_content =&gt; BOOL</h3>
<p>Optional. If true, incoming responses that have a recognised &quot;Content-Encoding&quot; are handled by the module, and decompressed content is passed to the body handling callback or returned in the &quot;HTTP::Response&quot;. See &quot;CONTENT DECODING&quot; below for details of which encoding types are recognised. When this option is enabled, outgoing requests also have the &quot;Accept-Encoding&quot; header added to them if it does not already exist.</p>
<p>Currently the default is false, because this behaviour is new, but it may default to true in a later version. Applications which care which behaviour applies should set this to a defined value to ensure it doesn't change.</p> <h3>SSL_*</h3>
<p>Additionally, any parameters whose names start with &quot;SSL_&quot; will be stored and passed on requests to perform SSL requests. This simplifies configuration of common SSL parameters.</p> <h3>require_SSL =&gt; BOOL</h3>
<p>Optional. If true, then any attempt to make a request that does not use SSL (either by calling &quot;request&quot;, or as a result of a redirection) will immediately fail.</p> <h3>SOCKS_*</h3>
<p><i>Since version 0.42.</i></p>
<p>Additionally, any parameters whose names start with &quot;SOCKS_&quot; will be stored and used by Net::Async::SOCKS to establish connections via a configured proxy.</p> <h2>METHODS</h2>
<p>The following methods documented in an &quot;await&quot; expression return Future instances.</p>
<p>When returning a Future, the following methods all indicate HTTP-level errors using the Future failure name of &quot;http&quot;. If the error relates to a specific response it will be included. The original request is also included.</p>

<pre>   $f-&gt;fail( $message, &quot;http&quot;, $response, $request )
</pre> <h3>do_request</h3>
<pre>   $response = await $http-&gt;do_request( %args );
</pre>
<p>Send an HTTP request to a server, returning a Future that will yield the response. The request may be represented by an HTTP::Request object, or a URI object, depending on the arguments passed.</p>
<p>The following named arguments are used for &quot;HTTP::Request&quot;s:</p>
<dl> 
<dt>request =&gt; HTTP::Request</dt> 
<dd>A reference to an &quot;HTTP::Request&quot; object</dd> 
<dt>host =&gt; STRING</dt> 
<dd>Hostname of the server to connect to</dd> 
<dt>port =&gt; INT or STRING</dt> 
<dd>Optional. Port number or service of the server to connect to. If not defined, will default to &quot;http&quot; or &quot;https&quot; depending on whether SSL is being used.</dd> 
<dt>family =&gt; INT or STRING</dt> 
<dd>Optional. Restricts the socket family for connecting. If not defined, will default to the globally-configured value in the object. The value may either be a &quot;PF_*&quot; constant directly, or the lowercase name of one such as &quot;inet&quot;.</dd> 
<dt>SSL =&gt; BOOL</dt> 
<dd>Optional. If true, an SSL connection will be used.</dd>
</dl>
<p>The following named arguments are used for &quot;URI&quot; requests:</p>
<dl> 
<dt>uri =&gt; URI or STRING</dt> 
<dd>A reference to a &quot;URI&quot; object, or a plain string giving the request URI. If the scheme is &quot;https&quot; then an SSL connection will be used.</dd> 
<dt>method =&gt; STRING</dt> 
<dd>Optional. The HTTP method name. If missing, &quot;GET&quot; is used.</dd> 
<dt>content =&gt; STRING or ARRAY ref</dt> 
<dd>Optional. The body content to use for &quot;PUT&quot; or &quot;POST&quot; requests. <p>If this is a plain scalar it will be used directly, and a &quot;content_type&quot; field must also be supplied to describe it.</p> <p>If this is an ARRAY ref and the request method is &quot;POST&quot;, it will be form encoded. It should contain an even-sized list of field names and values. For more detail see &quot;POST&quot; in HTTP::Request::Common.</p> </dd> 
<dt>content_type =&gt; STRING</dt> 
<dd>The type of non-form data &quot;content&quot;.</dd> 
<dt>user =&gt; STRING</dt> 
 
<dt>pass =&gt; STRING</dt> 
<dd>Optional. If both are given, the HTTP Basic Authorization header will be sent with these details.</dd> 
<dt>headers =&gt; ARRAY|HASH</dt> 
<dd>Optional. If provided, contains additional HTTP headers to set on the constructed request object. If provided as an ARRAY reference, it should contain an even-sized list of name/value pairs.</dd> 
<dt>proxy_host =&gt; STRING</dt> 
 
<dt>proxy_port =&gt; INT</dt> 
<dd><i>Since version 0.10.</i> <p>Optional. Override the hostname or port number implied by the URI.</p> </dd> 
<dt>proxy_path =&gt; PATH</dt> 
<dd><i>Since version 0.49.</i> <p>Optional. Set a UNIX socket path to use as a proxy. To make use of this, also set the &quot;family&quot; argument to &quot;unix&quot;.</p> </dd>
</dl>
<p>For either request type, it takes the following arguments:</p>
<dl> 
<dt>request_body =&gt; STRING | CODE | Future</dt> 
<dd>Optional. Allows request body content to be generated by a future or callback, rather than being provided as part of the &quot;request&quot; object. This can either be a plain string, a &quot;CODE&quot; reference to a generator function, or a future. <p>As this is passed to the underlying IO::Async::Stream &quot;write&quot; method, the usual semantics apply here. If passed a &quot;CODE&quot; reference, it will be called repeatedly whenever it's safe to write. The code should should return &quot;undef&quot; to indicate completion. If passed a &quot;Future&quot; it is expected to eventually yield the body value.</p> <p>As with the &quot;content&quot; parameter, the &quot;content_type&quot; field should be specified explicitly in the request header, as should the content length (typically via the HTTP::Request &quot;content_length&quot; method). See also <i>examples/PUT.pl</i>.</p> </dd> 
<dt>expect_continue =&gt; BOOL</dt> 
<dd>Optional. If true, sets the &quot;Expect&quot; request header to the value &quot;100-continue&quot; and does not send the &quot;request_body&quot; parameter until a &quot;100 Continue&quot; response is received from the server. If an error response is received then the &quot;request_body&quot; code, if present, will not be invoked.</dd> 
<dt>on_ready =&gt; CODE</dt> 
<dd>Optional. A callback that is invoked once a socket connection is established with the HTTP server, but before the request is actually sent over it. This may be used by the client code to inspect the socket, or perform any other operations on it. This code is expected to return a &quot;Future&quot;; only once that has completed will the request cycle continue. If it fails, that failure is propagated to the caller.  <pre>   $f = $on_ready-&gt;( $connection );
    </pre> </dd> 
<dt>on_redirect =&gt; CODE</dt> 
<dd>Optional. A callback that is invoked if a redirect response is received, before the new location is fetched. It will be passed the response and the new URL.  <pre>   $on_redirect-&gt;( $response, $location );
    </pre> </dd> 
<dt>on_body_write =&gt; CODE</dt> 
<dd>Optional. A callback that is invoked after each successful &quot;syswrite&quot; of the body content. This may be used to implement an upload progress indicator or similar. It will be passed the total number of bytes of body content written so far (i.e. excluding bytes consumed in the header).  <pre>   $on_body_write-&gt;( $written );
    </pre> </dd> 
<dt>max_redirects =&gt; INT</dt> 
<dd>Optional. How many levels of redirection to follow. If not supplied, will default to the value given in the constructor.</dd> 
<dt>timeout =&gt; NUM</dt> 
 
<dt>stall_timeout =&gt; NUM</dt> 
<dd>Optional. Overrides the object's configured timeout values for this one request. If not specified, will use the configured defaults. <p>On a timeout, the returned future will fail with either &quot;timeout&quot; or &quot;stall_timeout&quot; as the operation name.</p>  <pre>   ( $message, &quot;timeout&quot; ) = $f-&gt;failure;
    </pre> </dd>
</dl> <h3>do_request (void)</h3>
<pre>   $http-&gt;do_request( %args );
</pre>
<p>When not returning a future, the following extra arguments are used as callbacks instead:</p>
<dl> 
<dt>on_response =&gt; CODE</dt> 
<dd>A callback that is invoked when a response to this request has been received. It will be passed an HTTP::Response object containing the response the server sent.  <pre>   $on_response-&gt;( $response );
    </pre> </dd> 
<dt>on_header =&gt; CODE</dt> 
<dd>Alternative to &quot;on_response&quot;. A callback that is invoked when the header of a response has been received. It is expected to return a &quot;CODE&quot; reference for handling chunks of body content. This &quot;CODE&quot; reference will be invoked with no arguments once the end of the request has been reached, and whatever it returns will be used as the result of the returned &quot;Future&quot;, if there is one.  <pre>   $on_body_chunk = $on_header-&gt;( $header );
      $on_body_chunk-&gt;( $data );
      $response = $on_body_chunk-&gt;();
    </pre> </dd> 
<dt>on_error =&gt; CODE</dt> 
<dd>A callback that is invoked if an error occurs while trying to send the request or obtain the response. It will be passed an error message.  <pre>   $on_error-&gt;( $message );
    </pre> <p>If this is invoked because of a received &quot;4xx&quot; or &quot;5xx&quot; error code in an HTTP response, it will be invoked with the response and request objects as well.</p>  <pre>   $on_error-&gt;( $message, $response, $request );
    </pre> </dd>
</dl> <h3>GET, HEAD, PUT, ...</h3>
<pre>   $response = await $http-&gt;GET( $uri, %args );
   $response = await $http-&gt;HEAD( $uri, %args );
   $response = await $http-&gt;PUT( $uri, $content, %args );
   $response = await $http-&gt;POST( $uri, $content, %args );
</pre>
<p><i>Since version 0.36.</i></p>

<pre>   $response = await $http-&gt;PATCH( $uri, $content, %args );
</pre>
<p><i>Since version 0.48.</i></p>

<pre>   $response = await $http-&gt;DELETE( $uri, %args );
</pre>
<p><i>Since version 0.49.</i></p>
<p>Convenient wrappers for performing &quot;GET&quot;, &quot;HEAD&quot;, &quot;PUT&quot;, &quot;POST&quot;, &quot;PATCH&quot; or &quot;DELETE&quot; requests with a &quot;URI&quot; object and few if any other arguments, returning a &quot;Future&quot;.</p>
<p>Remember that &quot;POST&quot; with non-form data (as indicated by a plain scalar instead of an &quot;ARRAY&quot; reference of form data name/value pairs) needs a &quot;content_type&quot; key in %args.</p> <h2>SUBCLASS METHODS</h2>
<p>The following methods are intended as points for subclasses to override, to add extra functionallity.</p> <h3>prepare_request</h3>
<pre>   $http-&gt;prepare_request( $request );
</pre>
<p>Called just before the &quot;HTTP::Request&quot; object is sent to the server.</p> <h3>process_response</h3>
<pre>   $http-&gt;process_response( $response );
</pre>
<p>Called after a non-redirect &quot;HTTP::Response&quot; has been received from a server. The originating request will be set in the object.</p> <h2>CONTENT DECODING</h2>
<p>If the required decompression modules are installed and available, compressed content can be decoded. If the received &quot;Content-Encoding&quot; is recognised and the required module is available, the content is transparently decoded and the decoded content is returned in the resulting response object, or passed to the data chunk handler. In this case, the original &quot;Content-Encoding&quot; header will be deleted from the response, and its value will be available instead as &quot;X-Original-Content-Encoding&quot;.</p>
<p>The following content encoding types are recognised by these modules:</p>
<ul> <li>gzip (q=0.7) and deflate (q=0.5) <p>Recognised if Compress::Raw::Zlib version 2.057 or newer is installed.</p> </li> <li>bzip2 (q=0.8) <p>Recognised if Compress::Bzip2 version 2.10 or newer is installed.</p> </li>
</ul>
<p>Other content encoding types can be registered by calling the following method</p> <h3>register_decoder</h3>
<pre>   Net::Async::HTTP-&gt;register_decoder( $name, $q, $make_decoder )
</pre>
<p>Registers an encoding type called $name, at the quality value $q. In order to decode this encoding type, $make_decoder will be invoked with no paramters, and expected to return a CODE reference to perform one instance of decoding.</p>

<pre>   $decoder = $make_decoder-&gt;()
</pre>
<p>This decoder will be invoked on string buffers to decode them until the end of stream is reached, when it will be invoked with no arguments.</p>

<pre>   $content = $decoder-&gt;( $encoded_content )
   $content = $decoder-&gt;() # EOS
</pre> <h2>EXAMPLES</h2> <h3>Concurrent GET</h3>
<p>The &quot;Future&quot;-returning &quot;GET&quot; method makes it easy to await multiple URLs at once, by using the Future::Utils &quot;fmap_void&quot; utility</p>

<pre>   use Future::AsyncAwait;
   use Future::Utils qw( fmap_void );
   my @URLs = ( ... );
   my $http = Net::Async::HTTP-&gt;new( ... );
   $loop-&gt;add( $http );
   my $future = fmap_void {
      my ( $url ) = @_;
      $http-&gt;GET( $url )
           -&gt;on_done( sub {
              my $response = shift;
              say &quot;$url succeeded: &quot;, $response-&gt;code;
              say &quot;  Content-Type:&quot;, $response-&gt;content_type;
           } )
           -&gt;on_fail( sub {
              my $failure = shift;
              say &quot;$url failed: $failure&quot;;
           } );
   } foreach =&gt; \@URLs,
     concurrent =&gt; 5;
   await $future;
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>&lt;http://tools.ietf.org/html/rfc2616&gt; - Hypertext Transfer Protocol -- HTTP/1.1</dd>
</dl> <h2>SPONSORS</h2>
<p>Parts of this code, or bugfixes to it were paid for by</p>
<ul> <li>SocialFlow &lt;http://www.socialflow.com&gt;</li> <li>Shadowcat Systems &lt;http://www.shadow.cat&gt;</li> <li>NET-A-PORTER &lt;http://www.net-a-porter.com&gt;</li> <li>Cisco &lt;http://www.cisco.com&gt;</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
