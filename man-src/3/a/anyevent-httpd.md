---
title: "AnyEvent::HTTPD(3)"
name: "anyevent-httpd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-httpd/"
description: "AnyEvent::HTTPD – A simple lightweight event based web (application) server"
---

<p>AnyEvent::HTTPD – A simple lightweight event based web (application) server</p> <h2>VERSION</h2>
<p>Version 0.93</p> <h2>SYNOPSIS</h2>
<pre><code>    use AnyEvent::HTTPD;
    my $httpd = AnyEvent::HTTPD-&gt;new (port =&gt; 9090);
    $httpd-&gt;reg_cb (
       '/' =&gt; sub {
          my ($httpd, $req) = @_;
          $req-&gt;respond ({ content =&gt; ['text/html',
             "&lt;html&gt;&lt;body&gt;&lt;h1&gt;Hello World!&lt;/h1&gt;"
             . "&lt;a href=\"/test\"&gt;another test page&lt;/a&gt;"
             . "&lt;/body&gt;&lt;/html&gt;"
          ]});
       },
       '/test' =&gt; sub {
          my ($httpd, $req) = @_;
          $req-&gt;respond ({ content =&gt; ['text/html',
             "&lt;html&gt;&lt;body&gt;&lt;h1&gt;Test page&lt;/h1&gt;"
             . "&lt;a href=\"/\"&gt;Back to the main page&lt;/a&gt;"
             . "&lt;/body&gt;&lt;/html&gt;"
          ]});
       },
    );
    $httpd-&gt;run; # making a AnyEvent condition variable would also work</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple HTTPD for serving simple web application interfaces. It's completely event based and independend from any event loop by using the AnyEvent module.</p>
<p>It's HTTP implementation is a bit hacky, so before using this module make sure it works for you and the expected deployment. Feel free to improve the HTTP support and send in patches!</p>
<p>The documentation is currently only the source code, but next versions of this module will be better documented hopefully. See also the &quot;samples/&quot; directory in the AnyEvent::HTTPD distribution for basic starting points.</p> <h2>FEATURES</h2>
<ul> <li>support for GET and POST requests.</li> <li>support for HTTP 1.0 keep-alive.</li> <li>processing of &quot;x-www-form-urlencoded&quot; and &quot;multipart/form-data&quot; (&quot;multipart/mixed&quot;) encoded form parameters.</li> <li>support for streaming responses.</li> <li>with version 0.8 no more dependend on LWP for HTTP::Date.</li> <li>(limited) support for SSL</li>
</ul> <h2>METHODS</h2>
<p>The AnyEvent::HTTPD class inherits directly from AnyEvent::HTTPD::HTTPServer which inherits the event callback interface from Object::Event.</p>
<p>Event callbacks can be registered via the Object::Event API (see the documentation of Object::Event for details).</p>
<p>For a list of available events see below in the <i>EVENTS</i> section.</p>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>This is the constructor for a AnyEvent::HTTPD object. The %args hash may contain one of these key/value pairs:</dd>
</dl> <dl> 
<dt>host =&gt; $host</dt> 
<dd>The TCP address of the HTTP server will listen on. Usually 0.0.0.0 (the default), for a public server, or 127.0.0.1 for a local server.</dd> 
<dt>port =&gt; $port</dt> 
<dd>The TCP port the HTTP server will listen on. If undefined some free port will be used. You can get it via the &quot;port&quot; method.</dd> 
<dt>ssl =&gt; $tls_ctx</dt> 
<dd>If this option is given the server will listen for a SSL/TLS connection on the configured port. As $tls_ctx you can pass anything that you can pass as &quot;tls_ctx&quot; to an AnyEvent::Handle object. <p>Example:</p>  <pre>   my $httpd =
      AnyEvent::HTTPD-&gt;new (
         port =&gt; 443,
         ssl  =&gt; { cert_file =&gt; &quot;/path/to/my/server_cert_and_key.pem&quot; }
      );
    </pre> <p>Or:</p>  <pre>   my $httpd =
      AnyEvent::HTTPD-&gt;new (
         port =&gt; 443,
         ssl  =&gt; AnyEvent::TLS-&gt;new (...),
      );
    </pre> </dd> 
<dt>request_timeout =&gt; $seconds</dt> 
<dd>This will set the request timeout for connections. The default value is 60 seconds.</dd> 
<dt>backlog =&gt; $int</dt> 
<dd>The backlog argument defines the maximum length the queue of pending connections may grow to. The real maximum queue length will be 1.5 times more than the value specified in the backlog argument. <p>See also &quot;man 2 listen&quot;.</p> <p>By default will be set by AnyEvent::Socket&quot;::tcp_server&quot; to 128.</p> </dd> 
<dt>connection_class =&gt; $class</dt> 
<dd>This is a special parameter that you can use to pass your own connection class to AnyEvent::HTTPD::HTTPServer. This is only of interest to you if you plan to subclass AnyEvent::HTTPD::HTTPConnection.</dd> 
<dt>request_class =&gt; $class</dt> 
<dd>This is a special parameter that you can use to pass your own request class to AnyEvent::HTTPD. This is only of interest to you if you plan to subclass AnyEvent::HTTPD::Request.</dd> 
<dt>allowed_methods =&gt; $arrayref</dt> 
<dd>This parameter sets the allowed HTTP methods for requests, defaulting to GET, HEAD and POST. Each request received is matched against this list, and a '501 not implemented' is returned if no match is found. Requests using disallowed handlers will never trigger callbacks.</dd>
</dl> 
<dl> 
<dt><b>port</b></dt> 
<dd>Returns the port number this server is bound to.</dd> 
<dt><b>host</b></dt> 
<dd>Returns the host/ip this server is bound to.</dd> 
<dt><b>allowed_methods</b></dt> 
<dd>Returns an arrayref of allowed HTTP methods, possibly as set by the allowed_methods argument to the constructor.</dd> 
<dt><b>stop_request</b></dt> 
<dd>When the server walks the request URI path upwards you can stop the walk by calling this method. You can even stop further handling after the &quot;request&quot; event. <p>Example:</p>  <pre>   $httpd-&gt;reg_cb (
      '/test' =&gt; sub {
         my ($httpd, $req) = @_;
         # ...
         $httpd-&gt;stop_request; # will prevent that the callback below is called
      },
      '' =&gt; sub { # this one wont be called by a request to '/test'
         my ($httpd, $req) = @_;
         # ...
      }
   );
    </pre> </dd> 
<dt><b>run</b></dt> 
<dd>This method is a simplification of the &quot;AnyEvent&quot; condition variable idiom. You can use it instead of writing:  <pre>   my $cvar = AnyEvent-&gt;condvar;
   $cvar-&gt;wait;
    </pre> </dd> 
<dt><b>stop</b></dt> 
<dd>This will stop the HTTP server and return from the &quot;run&quot; method <b>if you started the server via that method!</b></dd>
</dl> <h2>EVENTS</h2>
<p>Every request goes to a specific URL. After a (GET or POST) request is received the URL's path segments are walked down and for each segment a event is generated. An example:</p>
<p>If the URL '/test/bla.jpg' is requestes following events will be generated:</p>

<pre>  '/test/bla.jpg' - the event for the last segment
  '/test'         - the event for the 'test' segment
  ''              - the root event of each request
</pre>
<p>To actually handle any request you just have to register a callback for the event name with the empty string. To handle all requests in the '/test' directory you have to register a callback for the event with the name '/test'. Here is an example how to register an event for the example URL above:</p>

<pre>   $httpd-&gt;reg_cb (
      '/test/bla.jpg' =&gt; sub {
         my ($httpd, $req) = @_;
         $req-&gt;respond ([200, 'ok', { 'Content-Type' =&gt; 'text/html' }, '&lt;h1&gt;Test&lt;/h1&gt;' }]);
      }
   );
</pre>
<p>See also &quot;stop_request&quot; about stopping the walk of the path segments.</p>
<p>The first argument to such a callback is always the AnyEvent::HTTPD object itself. The second argument ($req) is the AnyEvent::HTTPD::Request object for this request. It can be used to get the (possible) form parameters for this request or the transmitted content and respond to the request.</p>
<p>Along with the above mentioned events these events are also provided:</p>
<dl> 
<dt>request =&gt; $req</dt> 
<dd>Every request also emits the &quot;request&quot; event, with the same arguments and semantics as the above mentioned path request events. You can use this to implement your own request multiplexing. You can use &quot;stop_request&quot; to stop any further processing of the request as the &quot;request&quot; event is the first thing that is executed for an incoming request. <p>An example of one of many possible uses:</p>  <pre>   $httpd-&gt;reg_cb (
      request =&gt; sub {
         my ($httpd, $req) = @_;
         my $url = $req-&gt;url;
         if ($url-&gt;path =~ /\/images\/img_(\d+).jpg$/) {
            handle_image_request ($req, $1); # your task :)
            # stop the request from emitting further events
            # so that the '/images/img_001.jpg' and the
            # '/images' and '' events are NOT emitted:
            $httpd-&gt;stop_request;
         }
      }
   );
    </pre> </dd> 
<dt>client_connected =&gt; $host, $port</dt> 
 
<dt>client_disconnected =&gt; $host, $port</dt> 
<dd>These events are emitted whenever a client coming from &quot;$host:$port&quot; connects to your server or is disconnected from it.</dd>
</dl> <h2>CACHING</h2>
<p>Any response from the HTTP server will have &quot;Cache-Control&quot; set to &quot;max-age=0&quot; and also the &quot;Expires&quot; header set to the &quot;Date&quot; header. Meaning: Caching is disabled.</p>
<p>You can of course set those headers yourself in the response, or remove them by setting them to undef, but keep in mind that the default for those headers are like mentioned above.</p>
<p>If you need more support here you can send me a mail or even better: a patch :)</p> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-bs-httpd at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=AnyEvent-HTTPD&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc AnyEvent::HTTPD
</pre>
<p>You can also look for information at:</p>
<ul> <li>Git repository <p>&lt;http://git.ta-sa.org/AnyEvent-HTTPD.git&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=AnyEvent-HTTPD&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/AnyEvent-HTTPD&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/AnyEvent-HTTPD&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/AnyEvent-HTTPD&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<pre>   Andrey Smirnov   - for keep-alive patches.
   Pedro Melo       - for valuable input in general and patches.
   Nicholas Harteau - patch for ';' pair separator support,
                      patch for allowed_methods support
   Chris Kastorff   - patch for making default headers removable
                      and more fault tolerant w.r.t. case.
   Mons Anderson    - Optimizing the regexes in L&lt;AnyEvent::HTTPD::HTTPConnection&gt;
                      and adding the C&lt;backlog&gt; option to L&lt;AnyEvent::HTTPD&gt;.
</pre> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2011 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
