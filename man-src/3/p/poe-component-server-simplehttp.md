---
title: "POE::Component::Server::SimpleHTTP(3)"
name: "poe-component-server-simplehttp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-server-simplehttp/"
description: "POE::Component::Server::SimpleHTTP – Perl extension to serve HTTP requests in POE."
---

<p>POE::Component::Server::SimpleHTTP – Perl extension to serve HTTP requests in POE.</p> <h2>VERSION</h2>
<p>version 2.30</p> <h2>SYNOPSIS</h2>
<pre><code>        use POE;
        use POE::Component::Server::SimpleHTTP;
        # Start the server!
        POE::Component::Server::SimpleHTTP-&gt;new(
                'ALIAS'         =&gt;      'HTTPD',
                'PORT'          =&gt;      11111,
                'HOSTNAME'      =&gt;      'MySite.com',
                'HANDLERS'      =&gt;      [
                        {
                                'DIR'           =&gt;      '^/bar/.*',
                                'SESSION'       =&gt;      'HTTP_GET',
                                'EVENT'         =&gt;      'GOT_BAR',
                        },
                        {
                                'DIR'           =&gt;      '^/$',
                                'SESSION'       =&gt;      'HTTP_GET',
                                'EVENT'         =&gt;      'GOT_MAIN',
                        },
                        {
                                'DIR'           =&gt;      '^/foo/.*',
                                'SESSION'       =&gt;      'HTTP_GET',
                                'EVENT'         =&gt;      'GOT_NULL',
                        },
                        {
                                'DIR'           =&gt;      '.*',
                                'SESSION'       =&gt;      'HTTP_GET',
                                'EVENT'         =&gt;      'GOT_ERROR',
                        },
                ],
                'LOGHANDLER' =&gt; { 'SESSION' =&gt; 'HTTP_GET',
                                  'EVENT'   =&gt; 'GOT_LOG',
                },
                'LOG2HANDLER' =&gt; { 'SESSION' =&gt; 'HTTP_GET',
                                  'EVENT'   =&gt; 'POSTLOG',
                },
                # In the testing phase...
                'SSLKEYCERT'    =&gt;      [ 'private-key.pem', 'public-cert.pem' ],
                'SSLINTERMEDIATECACERT' =&gt;      'intermediate-ca-cert.pem',
        ) or die 'Unable to create the HTTP Server';
        # Create our own session to receive events from SimpleHTTP
        POE::Session-&gt;create(
                inline_states =&gt; {
                        '_start'        =&gt;      sub {   $_[KERNEL]-&gt;alias_set( 'HTTP_GET' );
                                                        $_[KERNEL]-&gt;post( 'HTTPD', 'GETHANDLERS', $_[SESSION], 'GOT_HANDLERS' );
                                                },
                        'GOT_BAR'       =&gt;      \&amp;GOT_REQ,
                        'GOT_MAIN'      =&gt;      \&amp;GOT_REQ,
                        'GOT_ERROR'     =&gt;      \&amp;GOT_ERR,
                        'GOT_NULL'      =&gt;      \&amp;GOT_NULL,
                        'GOT_HANDLERS'  =&gt;      \&amp;GOT_HANDLERS,
                        'GOT_LOG'       =&gt;      \&amp;GOT_LOG,
                },
        );
        # Start POE!
        POE::Kernel-&gt;run();
        sub GOT_HANDLERS {
                # ARG0 = HANDLERS array
                my $handlers = $_[ ARG0 ];
                # Move the first handler to the last one
                push( @$handlers, shift( @$handlers ) );
                # Send it off!
                $_[KERNEL]-&gt;post( 'HTTPD', 'SETHANDLERS', $handlers );
        }
        sub GOT_NULL {
                # ARG0 = HTTP::Request object, ARG1 = HTTP::Response object, ARG2 = the DIR that matched
                my( $request, $response, $dirmatch ) = @_[ ARG0 .. ARG2 ];
                # Kill this!
                $_[KERNEL]-&gt;post( 'HTTPD', 'CLOSE', $response );
        }
        sub GOT_REQ {
                # ARG0 = HTTP::Request object, ARG1 = HTTP::Response object, ARG2 = the DIR that matched
                my( $request, $response, $dirmatch ) = @_[ ARG0 .. ARG2 ];
                # Do our stuff to HTTP::Response
                $response-&gt;code( 200 );
                $response-&gt;content( 'Some funky HTML here' );
                # We are done!
                # For speed, you could use $_[KERNEL]-&gt;call( ... )
                $_[KERNEL]-&gt;post( 'HTTPD', 'DONE', $response );
        }
        sub GOT_ERR {
                # ARG0 = HTTP::Request object, ARG1 = HTTP::Response object, ARG2 = the DIR that matched
                my( $request, $response, $dirmatch ) = @_[ ARG0 .. ARG2 ];
                # Check for errors
                if ( ! defined $request ) {
                        $_[KERNEL]-&gt;post( 'HTTPD', 'DONE', $response );
                        return;
                }
                # Do our stuff to HTTP::Response
                $response-&gt;code( 404 );
                $response-&gt;content( "Hi visitor from " . $response-&gt;connection-&gt;remote_ip . ", Page not found -&gt; '" . $request-&gt;uri-&gt;path . "'" );
                # We are done!
                # For speed, you could use $_[KERNEL]-&gt;call( ... )
                $_[KERNEL]-&gt;post( 'HTTPD', 'DONE', $response );
        }
        sub GOT_LOG {
                # ARG0 = HTTP::Request object, ARG1 = remote IP
                my ($request, $remote_ip) = @_[ARG0,ARG1];
                # Do some sort of logging activity.
                # If the request was malformed, $request = undef
                # CHECK FOR A REQUEST OBJECT BEFORE USING IT.
        if( $request ) {
        {
                warn join(' ', time(), $remote_ip, $request-&gt;uri ), "\n";
        } else {
                warn join(' ', time(), $remote_ip, 'Bad request' ), "\n";
        }
                return;
        }</code></pre><h2>DESCRIPTION</h2>
<p>This module makes serving up HTTP requests a breeze in POE.</p>
<p>The hardest thing to understand in this module is the HANDLERS. That's it!</p>
<p>The standard way to use this module is to do this:</p>

<pre>        use POE;
        use POE::Component::Server::SimpleHTTP;
        POE::Component::Server::SimpleHTTP-&gt;new( ... );
        POE::Session-&gt;create( ... );
        POE::Kernel-&gt;run();
</pre> <h3>Starting SimpleHTTP</h3>
<p>To start SimpleHTTP, just call it's new method:</p>

<pre>        POE::Component::Server::SimpleHTTP-&gt;new(
                'ALIAS'         =&gt;      'HTTPD',
                'ADDRESS'       =&gt;      '192.168.1.1',
                'PORT'          =&gt;      11111,
                'HOSTNAME'      =&gt;      'MySite.com',
                'HEADERS'       =&gt;      {},
                'HANDLERS'      =&gt;      [ ],
        );
</pre>
<p>This method will die on error or return success.</p>
<p>This constructor accepts only 7 options.</p>
<dl> 
<dt>&quot;ALIAS&quot;</dt> 
<dd>This will set the alias SimpleHTTP uses in the POE Kernel. This will default to &quot;SimpleHTTP&quot;</dd> 
<dt>&quot;ADDRESS&quot;</dt> 
<dd>This value will be passed to POE::Wheel::SocketFactory to bind to, will use INADDR_ANY if it is nothing is provided (or IN6ADDR_ANY if DOMAIN is AF_INET6). For UNIX domain sockets, it should be a path describing the socket's filename. <p>If neither DOMAIN nor ADDRESS are specified, it will use IN6ADDR_ANY and AF_INET6.</p> </dd> 
<dt>&quot;PORT&quot;</dt> 
<dd>This value will be passed to POE::Wheel::SocketFactory to bind to.</dd> 
<dt>&quot;DOMAIN&quot;</dt> 
<dd>This value will be passed to POE::Wheel::SocketFactory to define the socket domain used (AF_INET, AF_INET6, AF_UNIX).</dd> 
<dt>&quot;HOSTNAME&quot;</dt> 
<dd>This value is for the HTTP::Request's URI to point to. If this is not supplied, SimpleHTTP will use Sys::Hostname to find it.</dd> 
<dt>&quot;HEADERS&quot;</dt> 
<dd>This should be a hashref, that will become the default headers on all HTTP::Response objects. You can override this in individual requests by setting it via $request-&gt;header( ... ) <p>For more information, consult the HTTP::Headers module.</p> </dd> 
<dt>&quot;HANDLERS&quot;</dt> 
<dd>This is the hardest part of SimpleHTTP :) <p>You supply an array, with each element being a hash. All the hashes should contain those 3 keys:</p> <p>DIR	-&gt;	The regexp that will be used, more later.</p> <p>SESSION	-&gt;	The session to send the input</p> <p>EVENT	-&gt;	The event to trigger</p> <p>The DIR key should be a valid regexp. This will be matched against the current request path. Pseudocode is: if ( $path =~ /$DIR/ )</p> <p>NOTE: The path is UNIX style, not MSWIN style ( /blah/foo not \blah\foo )</p> <p>Now, if you supply 100 handlers, how will SimpleHTTP know what to do? Simple! By passing in an array in the first place, you have already told SimpleHTTP the order of your handlers. They will be tried in order, and if a match is not found, SimpleHTTP will return a 404 response.</p> <p>This allows some cool things like specifying 3 handlers with DIR of: '^/foo/.*', '^/$', '.*'</p> <p>Now, if the request is not in /foo or not root, your 3rd handler will catch it, becoming the &quot;404 not found&quot; handler!</p> <p>NOTE: You might get weird Session/Events, make sure your handlers are in order, for example: '^/', '^/foo/.*' The 2nd handler will NEVER get any requests, as the first one will match ( no $ in the regex )</p> <p>Now, here's what a handler receives:</p> <p>ARG0 -&gt; HTTP::Request object</p> <p>ARG1 -&gt; POE::Component::Server::SimpleHTTP::Response object</p> <p>ARG2 -&gt; The exact DIR that matched, so you can see what triggered what</p> <p>NOTE: If ARG0 is undef, that means POE::Filter::HTTPD encountered an error parsing the client request, simply modify the HTTP::Response object and send some sort of generic error. SimpleHTTP will set the path used in matching the DIR regexes to an empty string, so if there is a &quot;catch-all&quot; DIR regex like '.*', it will catch the errors, and only that one.</p> <p>NOTE: The only way SimpleHTTP will leak memory ( hopefully heh ) is if you discard the SimpleHTTP::Response object without sending it back to SimpleHTTP via the DONE/CLOSE events, so never do that!</p> </dd> 
<dt>&quot;KEEPALIVE&quot;</dt> 
<dd>Set to true to enable HTTP keep-alive support. Connections will be kept alive until the client closes the connection. All HTTP/1.1 connections are kept-open, unless you set the response &quot;Connection&quot; header to &quot;close&quot;.  <pre>    $response-&gt;header( Connection =&gt; 'close' );
    </pre> <p>If you want more control, use POE::Component::Server::HTTP::KeepAlive.</p> </dd> 
<dt>&quot;LOGHANDLER&quot;</dt> 
<dd>Expects a hashref with the following key, values: <p>SESSION	-&gt;	The session to send the input</p> <p>EVENT	-&gt;	The event to trigger</p> <p>You will receive an event for each request to the server from clients. Malformed client requests will not be passed into the handler. Instead undef will be passed. Event is called before ANY content handler is called.</p> <p>The event will have the following parameters:</p> <p>ARG0 -&gt; HTTP::Request object/undef if client request was malformed.</p> <p>ARG1 -&gt; the IP address of the client</p> </dd> 
<dt>&quot;LOG2HANDLER&quot;</dt> 
<dd>Expect a hashref with the following key, values: <p>SESSION	-&gt;	The session to send the input</p> <p>EVENT	-&gt;	The event to trigger</p> <p>You will receive an event for each response that hit DONE call. Malformed client requests will not be passed into the handler. Event is after processing all content handlers.</p> <p>The event will have the following parameters:</p> <p>ARG0 -&gt; HTTP::Request object</p> <p>ARG1 -&gt; HTTP::Response object</p> <p>That makes possible following code:</p>  <pre>        my ($login, $password) = $request-&gt;authorization_basic();
        printf STDERR &quot;%s - %s [%s] \&quot;%s %s %s\&quot; %d %d\n&quot;,
                $response-&gt;connection-&gt;remote_ip, $login||'-', POSIX::strftime(&quot;%d/%b/%Y:%T %z&quot;,localtime(time())),
                $request-&gt;method(), $request-&gt;uri()-&gt;path(), $request-&gt;protocol(),
                $response-&gt;code(), length($response-&gt;content());
    </pre> <p>Emulate apache-like logs for PoCo::Server::SimpleHTTP</p> </dd> 
<dt>&quot;SETUPHANDLER&quot;</dt> 
<dd>Expects a hashref with the following key, values: <p>SESSION	-&gt;	The session to send the input</p> <p>EVENT	-&gt;	The event to trigger</p> <p>You will receive an event when the listener wheel has been setup.</p> <p>Currently there are no parameters returned.</p> </dd> 
<dt>&quot;SSLKEYCERT&quot;</dt> 
<dd>This should be an arrayref of only 2 elements - the private key and public certificate locations. Now, this is still in the experimental stage, and testing is greatly welcome! <p>Again, this will automatically turn every incoming connection into a SSL socket. Once enough testing has been done, this option will be augmented with more SSL stuff!</p> </dd> 
<dt>&quot;SSLINTERMEDIATECACERT&quot;</dt> 
<dd>This option is needed in case the SSL certificate references an intermediate certification authority certificate.</dd> 
<dt>&quot;PROXYMODE&quot;</dt> 
<dd>Set this to a true value to enable the server to act as a proxy server, ie. it won't mangle the HTTP::Request URI.</dd>
</dl> <h3>Events</h3>
<p>SimpleHTTP is so simple, there are only 8 events available.</p>
<dl> 
<dt>&quot;DONE&quot;</dt> 
<dd> <pre>        This event accepts only one argument: the HTTP::Response object we sent to the handler.
        Calling this event implies that this particular request is done, and will proceed to close the socket.
        NOTE: This method automatically sets those 3 headers if they are not already set:
                Date            -&gt;      Current date stringified via HTTP::Date-&gt;time2str
                Content-Type    -&gt;      text/html
                Content-Length  -&gt;      length( $response-&gt;content )
        To get greater throughput and response time, do not post() to the DONE event, call() it!
        However, this will force your program to block while servicing web requests...
    </pre> </dd> 
<dt>&quot;CLOSE&quot;</dt> 
<dd> <pre>        This event accepts only one argument: the HTTP::Response object we sent to the handler.
        Calling this event will close the socket, not sending any output
    </pre> </dd> 
<dt>&quot;GETHANDLERS&quot;</dt> 
<dd> <pre>        This event accepts 2 arguments: The session + event to send the response to
        This event will send back the current HANDLERS array ( deep-cloned via Storable::dclone )
        The resulting array can be played around to your tastes, then once you are done...
    </pre> </dd> 
<dt>&quot;SETHANDLERS&quot;</dt> 
<dd> <pre>        This event accepts only one argument: pointer to HANDLERS array
        BEWARE: if there is an error in the HANDLERS, SimpleHTTP will die!
    </pre> </dd> 
<dt>&quot;SETCLOSEHANDLER&quot;</dt> 
<dd> <pre>    $_[KERNEL]-&gt;call( $_[SENDER], 'SETCLOSEHANDLER', $connection,
                      $event, @args );
    </pre> <p>Calls $event in the current session when $connection is closed. You could use for persistent connection handling.</p> <p>Multiple session may register close handlers.</p> <p>Calling SETCLOSEHANDLER without $event to remove the current session's handler:</p>  <pre>   $_[KERNEL]-&gt;call( $_[SENDER], 'SETCLOSEHANDLER', $connection );
    </pre> <p>You <b>must</b> make sure that @args doesn't cause a circular reference. Ideally, use &quot;$connection-&quot;ID&gt; or some other unique value associated with this $connection.</p> </dd> 
<dt>&quot;STARTLISTEN&quot;</dt> 
<dd> <pre>        Starts the listening socket, if it was shut down
    </pre> </dd> 
<dt>&quot;STOPLISTEN&quot;</dt> 
<dd> <pre>        Simply a wrapper for SHUTDOWN GRACEFUL, but will not shutdown SimpleHTTP if there is no more requests
    </pre> </dd> 
<dt>&quot;SHUTDOWN&quot;</dt> 
<dd> <pre>        Without arguments, SimpleHTTP does this:
                Close the listening socket
                Kills all pending requests by closing their sockets
                Removes it's alias
        With an argument of 'GRACEFUL', SimpleHTTP does this:
                Close the listening socket
                Waits for all pending requests to come in via DONE/CLOSE, then removes it's alias
    </pre> </dd> 
<dt>&quot;STREAM&quot;</dt> 
<dd> <pre>        With a $response argument it streams the content and calls back the streaming event
        of the user's session (or with the dont_flush option you're responsible for calling
        back your session's streaming event).
        To use the streaming feature see below.
    </pre> </dd>
</dl> <h3>Streaming with SimpleHTTP</h3>
<p>It's possible to send data as a stream to clients (unbuffered and integrated in the POE loop).</p>
<p>Just create your session to receive events from SimpleHTTP as usually and add a streaming event, this event will be triggered over and over each time you set the $response to a streaming state and once you trigger it:</p>

<pre>   # sets the response as streamed within our session which alias is HTTP_GET
   # with the event GOT_STREAM
   $response-&gt;stream(
      session     =&gt; 'HTTP_GET',
      event       =&gt; 'GOT_STREAM',
      dont_flush  =&gt; 1
   );
   # then you can simply yield your streaming event, once the GOT_STREAM event
   # has reached its end it will be triggered again and again, until you
   # send a CLOSE event to the kernel with the appropriate response as parameter
   $kernel-&gt;yield('GOT_STREAM', $response);
</pre>
<p>The optional dont_flush option gives the user the ability to control the callback to the streaming event, which means once your stream event has reached its end it won't be called, you have to call it back.</p>
<p>You can now send data by chunks and either call yourself back (via POE) or shutdown when your streaming is done (EOF for example).</p>

<pre>   sub GOT_STREAM {
      my ( $kernel, $heap, $response ) = @_[KERNEL, HEAP, ARG0];
      # sets the content of the response
      $response-&gt;content(&quot;Hello World\n&quot;);
      # send it to the client
      POE::Kernel-&gt;post('HTTPD', 'STREAM', $response);
      # if we have previously set the dont_flush option
      # we have to trigger our event back until the end of
      # the stream like this (that can be a yield, of course):
      #
      # $kernel-&gt;delay('GOT_STREAM', 1, $stream );
      # otherwise the GOT_STREAM event is triggered continuously until
      # we call the CLOSE event on the response like that :
      #
      if ($heap{'streaming_is_done'}) {
         # close the socket and end the stream
         POE::Kernel-&gt;post('HTTPD', 'CLOSE', $response );
      }
   }
</pre>
<p>The dont_flush option is there to be able to control the frequency of flushes to the client.</p> <h3>SimpleHTTP Notes</h3>
<p>You can enable debugging mode by doing this:</p>

<pre>        sub POE::Component::Server::SimpleHTTP::DEBUG () { 1 }
        use POE::Component::Server::SimpleHTTP;
</pre>
<p>Also, this module will try to keep the Listening socket alive. if it dies, it will open it again for a max of 5 retries.</p>
<p>You can override this behavior by doing this:</p>

<pre>        sub POE::Component::Server::SimpleHTTP::MAX_RETRIES () { 10 }
        use POE::Component::Server::SimpleHTTP;
</pre>
<p>For those who are pondering about basic-authentication, here's a tiny snippet to put in the Event handler</p>

<pre>        # Contributed by Rocco Caputo
        sub Got_Request {
                # ARG0 = HTTP::Request, ARG1 = HTTP::Response
                my( $request, $response ) = @_[ ARG0, ARG1 ];
                # Get the login
                my ( $login, $password ) = $request-&gt;authorization_basic();
                # Decide what to do
                if ( ! defined $login or ! defined $password ) {
                        # Set the authorization
                        $response-&gt;header( 'WWW-Authenticate' =&gt; 'Basic realm=&quot;MyRealm&quot;' );
                        $response-&gt;code( 401 );
                        $response-&gt;content( 'FORBIDDEN.' );
                        # Send it off!
                        $_[KERNEL]-&gt;post( 'SimpleHTTP', 'DONE', $response );
                } else {
                        # Authenticate the user and move on
                }
        }
</pre> <h3>EXPORT</h3>
<p>Nothing.</p> <h2>ABSTRACT</h2>
<pre>        An easy to use HTTP daemon for POE-enabled programs
</pre> <h2>SEE ALSO</h2>
<pre>        L&lt;POE&gt;
        L&lt;POE::Filter::HTTPD&gt;
        L&lt;HTTP::Request&gt;
        L&lt;HTTP::Response&gt;
        L&lt;POE::Component::Server::SimpleHTTP::Connection&gt;
        L&lt;POE::Component::Server::SimpleHTTP::Response&gt;
        L&lt;POE::Component::Server::SimpleHTTP::PreFork&gt;
        L&lt;POE::Component::SSLify&gt;
</pre> <h2>AUTHOR</h2>
<p>Apocalypse &lt;APOCAL@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Apocalypse, Chris Williams, Eriam Schaffter, Marlon Bailey and Philip Gwyn.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
