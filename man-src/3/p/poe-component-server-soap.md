---
title: "POE::Component::Server::SOAP(3)"
name: "poe-component-server-soap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-component-server-soap/"
description: "POE::Component::Server::SOAP – publish POE event handlers via SOAP over HTTP"
---

<p>POE::Component::Server::SOAP – publish POE event handlers via SOAP over HTTP</p> <h2>SYNOPSIS</h2>
<pre><code>        use POE;
        use POE::Component::Server::SOAP;
        POE::Component::Server::SOAP-&gt;new(
                'ALIAS'         =&gt;      'MySOAP',
                'ADDRESS'       =&gt;      'localhost',
                'PORT'          =&gt;      32080,
                'HOSTNAME'      =&gt;      'MyHost.com',
        );
        POE::Session-&gt;create(
                'inline_states' =&gt;      {
                        '_start'        =&gt;      \&amp;setup_service,
                        '_stop'         =&gt;      \&amp;shutdown_service,
                        'Sum_Things'    =&gt;      \&amp;do_sum,
                },
        );
        $poe_kernel-&gt;run;
        exit 0;
        sub setup_service {
                my $kernel = $_[KERNEL];
                $kernel-&gt;alias_set( 'MyServer' );
                $kernel-&gt;post( 'MySOAP', 'ADDMETHOD', 'MyServer', 'Sum_Things' );
        }
        sub shutdown_service {
                $_[KERNEL]-&gt;post( 'MySOAP', 'DELMETHOD', 'MyServer', 'Sum_Things' );
        }
        sub do_sum {
                my $response = $_[ARG0];
                my $params = $response-&gt;soapbody;
                my $sum = 0;
                while (my ($field, $value) = each(%$params)) {
                        $sum += $value;
                }
                # Fake an error
                if ( $sum &lt; 100 ) {
                        $_[KERNEL]-&gt;post( 'MySOAP', 'FAULT', $response, 'Client.Add.Error', 'The sum must be above 100' );
                } else {
                        # Add the content
                        $response-&gt;content( "Thanks.  Sum is: $sum" );
                        $_[KERNEL]-&gt;post( 'MySOAP', 'DONE', $response );
                }
        }</code></pre><h2>ABSTRACT</h2>
<pre>        An easy to use SOAP/1.1 daemon for POE-enabled programs
</pre> <h2>DESCRIPTION</h2>
<p>This module makes serving SOAP/1.1 requests a breeze in POE.</p>
<p>The hardest thing to understand in this module is the SOAP Body. That's it!</p>
<p>The standard way to use this module is to do this:</p>

<pre>        use POE;
        use POE::Component::Server::SOAP;
        POE::Component::Server::SOAP-&gt;new( ... );
        POE::Session-&gt;create( ... );
        POE::Kernel-&gt;run();
</pre>
<p>POE::Component::Server::SOAP is a bolt-on component that can publish event handlers via SOAP over HTTP. Currently, this module only supports SOAP/1.1 requests, work will be done in the future to support SOAP/1.2 requests. The HTTP server is done via POE::Component::Server::SimpleHTTP.</p> <h3>Starting Server::SOAP</h3>
<p>To start Server::SOAP, just call it's new method:</p>

<pre>        POE::Component::Server::SOAP-&gt;new(
                'ALIAS'         =&gt;      'MySOAP',
                'ADDRESS'       =&gt;      '192.168.1.1',
                'PORT'          =&gt;      11111,
                'HOSTNAME'      =&gt;      'MySite.com',
                'HEADERS'       =&gt;      {},
        );
</pre>
<p>This method will die on error or return success.</p>
<p>This constructor accepts only 7 options.</p>
<dl> 
<dt>&quot;ALIAS&quot;</dt> 
<dd>This will set the alias Server::SOAP uses in the POE Kernel. This will default to &quot;SOAPServer&quot;</dd> 
<dt>&quot;ADDRESS&quot;</dt> 
<dd>This value will be passed to POE::Component::Server::SimpleHTTP to bind to. <p>Examples: 	ADDRESS =&gt; 0			# Bind to all addresses + localhost 	ADDRESS =&gt; 'localhost'		# Bind to localhost 	ADDRESS =&gt; '192.168.1.1'	# Bind to specified IP</p> </dd> 
<dt>&quot;PORT&quot;</dt> 
<dd>This value will be passed to POE::Component::Server::SimpleHTTP to bind to.</dd> 
<dt>&quot;HOSTNAME&quot;</dt> 
<dd>This value is for the HTTP::Request's URI to point to. If this is not supplied, POE::Component::Server::SimpleHTTP will use Sys::Hostname to find it.</dd> 
<dt>&quot;HEADERS&quot;</dt> 
<dd>This should be a hashref, that will become the default headers on all HTTP::Response objects. You can override this in individual requests by setting it via $response-&gt;header( ... ) <p>The default header is: 	Server =&gt; 'POE::Component::Server::SOAP/' . $VERSION</p> <p>For more information, consult the HTTP::Headers module.</p> </dd> 
<dt>&quot;MUSTUNDERSTAND&quot;</dt> 
<dd>This is a boolean value, controlling whether Server::SOAP will check for this value in the Headers and Fault if it is present. This will default to true.</dd> 
<dt>&quot;SIMPLEHTTP&quot;</dt> 
<dd>This allows you to pass options to the SimpleHTTP backend. One of the real reasons is to support SSL in Server::SOAP, yay! To learn how to use SSL, please consult the POE::Component::Server::SimpleHTTP documentation. Of course, you could totally screw up things, just use this with caution :) <p>You must pass a hash reference as the value, because it will be expanded and put in the Server::SimpleHTTP-&gt;<b>new()</b> constructor.</p> </dd>
</dl> <h3>Events</h3>
<p>There are only a few ways to communicate with Server::SOAP.</p>
<dl> 
<dt>&quot;ADDMETHOD&quot;</dt> 
<dd> <pre>        This event accepts four arguments:
                - The intended session alias
                - The intended session event
                - The public service name       ( not required -&gt; defaults to session alias )
                - The public method name        ( not required -&gt; defaults to session event )
        Calling this event will add the method to the registry.
        NOTE: This will overwrite the old definition of a method if it exists!
    </pre> </dd> 
<dt>&quot;DELMETHOD&quot;</dt> 
<dd> <pre>        This event accepts two arguments:
                - The service name
                - The method name
        Calling this event will remove the method from the registry.
        NOTE: if the service now contains no methods, it will also be removed.
    </pre> </dd> 
<dt>&quot;DELSERVICE&quot;</dt> 
<dd> <pre>        This event accepts one argument:
                - The service name
        Calling this event will remove the entire service from the registry.
    </pre> </dd> 
<dt>&quot;DONE&quot;</dt> 
<dd> <pre>        This event accepts only one argument: the SOAP::Response object we sent to the handler.
        Calling this event implies that this particular request is done, and will proceed to close the socket.
        The content in $response-&gt;content() will be automatically serialized via SOAP::Lite's SOAP::Serializer
        NOTE: This method automatically sets some parameters:
                - HTTP Status = 200 ( if not defined )
                - HTTP Header value of 'Content-Type' = 'text/xml'
        To get greater throughput and response time, do not post() to the DONE event, call() it!
        However, this will force your program to block while servicing SOAP requests...
    </pre> </dd> 
<dt>&quot;RAWDONE&quot;</dt> 
<dd> <pre>        This event accepts only one argument: the SOAP::Response object we sent to the handler.
        Calling this event implies that this particular request is done, and will proceed to close the socket.
        The only difference between this and the DONE event is that the content in $response-&gt;content() will not
        be serialized and passed through intact to the SOAP envelope. This is useful if you generate the xml yourself.
        NOTE:
                - The xml content does not need to have a &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;&gt; header
                - In SOAP::Lite, the client sees '&lt;foo&gt;54&lt;/foo&gt;&lt;bar&gt;89&lt;/bar&gt;' as '54' only!
                        The solution is to enclose the xml in another name, i.e. '&lt;data&gt;&lt;foo&gt;54&lt;/foo&gt;&lt;bar&gt;89&lt;/bar&gt;&lt;/data&gt;'
                - If the xml is malformed or is not escaped properly, the client will get terribly confused!
        It will be inserted here:
                ...&lt;soap:Body&gt;&lt;namesp4:TestResponse xmlns:namesp4=&quot;http://localhost:32080/&quot;&gt;YOURSTUFFHERE&lt;/namesp4:TestResponse&gt;&lt;/soap:Body&gt;...
    </pre> </dd> 
<dt>&quot;FAULT&quot;</dt> 
<dd> <pre>        This event accepts five arguments:
                - the HTTP::Response object we sent to the handler
                - SOAP Fault Code       ( not required -&gt; defaults to 'Server' )
                - SOAP Fault String     ( not required -&gt; defaults to 'Application Faulted' )
                - SOAP Fault Detail     ( not required )
                - SOAP Fault Actor      ( not required )
        Again, calling this event implies that this particular request is done, and will proceed to close the socket.
        Calling this event will generate a SOAP Fault and return it to the client.
        NOTE: This method automatically sets some parameters:
                - HTTP Status = 500 ( if not defined )
                - HTTP Header value of 'Content-Type' = 'text/xml'
                - HTTP Content = SOAP Envelope of the fault ( overwriting anything that was there )
    </pre> </dd> 
<dt>&quot;RAWFAULT&quot;</dt> 
<dd> <pre>        This event accepts only one argument: the SOAP::Response object we sent to the handler.
        Calling this event implies that this particular request is done, and will proceed to close the socket.
        The only difference between this and the FAULT event is that you are given freedom to create your own xml for the
        fault. It will be passed through intact to the SOAP envelope. Be sure to read the SOAP specs :)
        This is very similar to the RAWDONE event, so go read the notes up there!
        It will be inserted here:
                ...&lt;soap:Body&gt;YOURSTUFFHERE&lt;/soap:Body&gt;...
    </pre> </dd> 
<dt>&quot;CLOSE&quot;</dt> 
<dd> <pre>        This event accepts only one argument: the SOAP::Response object we sent to the handler.
        Calling this event will proceed to close the socket, not sending any output.
    </pre> </dd> 
<dt>&quot;STARTLISTEN&quot;</dt> 
<dd> <pre>        Starts the listening socket, if it was shut down
    </pre> </dd> 
<dt>&quot;STOPLISTEN&quot;</dt> 
<dd> <pre>        Simply a wrapper for SHUTDOWN GRACEFUL, but will not shutdown Server::SOAP if there is no more requests
    </pre> </dd> 
<dt>&quot;SHUTDOWN&quot;</dt> 
<dd> <pre>        Without arguments, Server::SOAP does this:
                Close the listening socket
                Kills all pending requests by closing their sockets
                Removes it's alias
        With an argument of 'GRACEFUL', Server::SOAP does this:
                Close the listening socket
                Waits for all pending requests to come in via DONE/FAULT/CLOSE, then removes it's alias
    </pre> </dd>
</dl> <h3>Processing Requests</h3>
<p>if you're new to the world of SOAP, reading the documentation by the excellent author of SOAP::Lite is recommended! It also would help to read some stuff at http://www.soapware.org/ -&gt; they have some excellent links :)</p>
<p>Now, once you have set up the services/methods, what do you expect from Server::SOAP? Every request is pretty straightforward, you just get a Server::SOAP::Response object in ARG0.</p>

<pre>        The Server::SOAP::Response object contains a wealth of information about the specified request:
                - There is the SimpleHTTP::Connection object, which gives you connection information
                - There is the various SOAP accessors provided via Server::SOAP::Response
                - There is the HTTP::Request object
        Example information you can get:
                $response-&gt;connection-&gt;remote_ip()      # IP of the client
                $response-&gt;soaprequest-&gt;uri()           # Original URI
                $response-&gt;soapmethod()                 # The SOAP method that was called
                $response-&gt;soapbody()                   # The arguments to the method
</pre>
<p>Probably the most important part of SOAP::Response is the body of the message, which contains the arguments to the method call. The data in the body is a hash, for more information look at SOAP::Lite -&gt; SOAP::Deserializer.</p>
<p>I cannot guarantee what will be in the body, it is all up to the SOAP serializer/deserializer. I can provide some examples:</p>

<pre>        NOTE: It is much easier to play around with parameters if they are properly encoded.
        If you are using SOAP::Lite, make extensive use of SOAP::Data-&gt;name() to create parameters :)
        Calling a SOAP method with no arguments:
                print SOAP::Lite
                        -&gt; uri('http://localhost:32080/')
                        -&gt; proxy('http://localhost:32080/?session=MyServer')
                        -&gt; Sum_Things()
                        -&gt; result
        The body will look like this:
                $VAR1 = undef;
        Calling a SOAP method with multiple arguments:
                print SOAP::Lite
                        -&gt; uri('http://localhost:32080/')
                        -&gt; proxy('http://localhost:32080/?session=MyServer')
                        -&gt; Sum_Things( 8, 6, 7, 5, 3, 0, 9, 183 )
                        -&gt; result
        The body will look like this:
                $VAR1 = {
                        'c-gensym17' =&gt; '183',
                        'c-gensym5' =&gt; '6',
                        'c-gensym13' =&gt; '0',
                        'c-gensym11' =&gt; '3',
                        'c-gensym15' =&gt; '9',
                        'c-gensym9' =&gt; '5',
                        'c-gensym3' =&gt; '8',
                        'c-gensym7' =&gt; '7'
                };
                NOTE: The original array ordering can be received by sorting on the keys.
        Calling a SOAP method with an arrayref
                print SOAP::Lite
                        -&gt; uri('http://localhost:32080/')
                        -&gt; proxy('http://localhost:32080/?session=MyServer')
                        -&gt; Sum_Things(
                                [ 8, 6, 7, 5, 3, 0, 9, 183 ]
                                )
                        -&gt; result
        The body will look like this:
                $VAR1 = {
                        'Array' =&gt; [
                                '8',
                                '6',
                                '7',
                                '5',
                                '3',
                                '0',
                                '9',
                                '183'
                        ]
                };
        Calling a SOAP method with a hash:
                print SOAP::Lite
                        -&gt; uri('http://localhost:32080/')
                        -&gt; proxy('http://localhost:32080/?session=MyServer')
                        -&gt; Sum_Things(  {
                                'FOO'   =&gt;      'bax',
                                'Hello' =&gt;      'World!',
                        }       )
                        -&gt; result
        The body will look like this:
                $VAR1 = {
                        'c-gensym21' =&gt; {
                                'Hello' =&gt; 'World!',
                                'FOO' =&gt; 'bax',
                        }
                };
        Calling a SOAP method using SOAP::Data methods:
                print SOAP::Lite
                        -&gt; uri('http://localhost:32080/')
                        -&gt; proxy('http://localhost:32080/?session=MyServer')
                        -&gt; Sum_Things(
                                SOAP::Data-&gt;name( 'Foo', 'harz' ),
                                SOAP::Data-&gt;name( 'Param', 'value' ),
                        )-&gt; result
        The body will look like this:
                $VAR1 = {
                        'Param' =&gt; 'value',
                        'Foo' =&gt; 'harz'
                };
</pre>
<p>Simply experiment using Data::Dumper and you'll quickly get the hang of it!</p>
<p>When you're done with the SOAP request, stuff whatever output you have into the content of the response object.</p>

<pre>        $response-&gt;content( 'The result is ... ' );
</pre>
<p>The only thing left to do is send it off to the DONE event :)</p>

<pre>        $_[KERNEL]-&gt;post( 'MySOAP', 'DONE', $response );
</pre>
<p>If there's an error, you can send it to the FAULT event, which will convert it into a SOAP fault.</p>

<pre>        # See this website for more details about what &quot;SOAP Fault&quot; is :)
        # http://www.w3.org/TR/2000/NOTE-SOAP-20000508/#_Toc478383507
        $_[KERNEL]-&gt;post( 'MySOAP', 'FAULT', $response, 'Client.Authentication', 'Invalid password' );
</pre> <h3>Server::SOAP Notes</h3>
<p>This module is very picky about capitalization!</p>
<p>All of the options are uppercase, to avoid confusion.</p>
<p>You can enable debugging mode by doing this:</p>

<pre>        sub POE::Component::Server::SOAP::DEBUG () { 1 }
        use POE::Component::Server::SOAP;
</pre>
<p>In the case you want to see the raw xml being received/sent to the client, set DEBUG to 2.</p>
<p>Yes, I broke a lot of things in the release ( 1.01 ), but Rocco agreed that it's best to break things as early as possible, so that development can move on instead of being stuck on legacy issues.</p> <h3>Using SSL</h3>
<p>So you want to use SSL in Server::SOAP? Here's a example on how to do it:</p>

<pre>        POE::Component::Server::SOAP-&gt;new(
                ...
                'SIMPLEHTTP'    =&gt;      {
                        'SSLKEYCERT'    =&gt;      [ 'public-key.pem', 'public-cert.pem' ],
                },
        );
        # And that's it provided you've already created the necessary key + certificate file :)
</pre>
<p>Ah, to use SSL in SOAP::Lite, simply use https://blah.com instead of http://blah.com</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc POE::Component::Server::SOAP
</pre> <h3>Websites</h3>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/POE-Component-Server-SOAP&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/POE-Component-Server-SOAP&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=POE-Component-Server-SOAP&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/POE-Component-Server-SOAP&gt;</p> </li>
</ul> <h3>Bugs</h3>
<p>Please report any bugs or feature requests to &quot;bug-poe-component-server-soap at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=POE-Component-Server-SOAP&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SEE ALSO</h2>
<p>The examples directory that came with this component.</p>
<p>POE</p>
<p>HTTP::Response</p>
<p>HTTP::Request</p>
<p>POE::Component::Server::SOAP::Response</p>
<p>POE::Component::Server::SimpleHTTP</p>
<p>SOAP::Lite</p>
<p>POE::Component::SSLify</p> <h2>AUTHOR</h2>
<p>Apocalypse &lt;apocal@cpan.org&gt;</p>
<p>I took over this module from Rocco Caputo. Here is his stuff:</p>

<pre>        POE::Component::Server::SOAP is Copyright 2002 by Rocco Caputo.  All
        rights are reserved.  POE::Component::Server::SOAP is free software;
        you may redistribute it and/or modify it under the same terms as Perl
        itself.
        Rocco may be contacted by e-mail via rcaputo@cpan.org.
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2009 by Apocalypse</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
