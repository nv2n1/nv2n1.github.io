---
title: "Feersum(3)"
name: "feersum"
section: "3"
letter: "f"
url: "/docs/linux/man/3-feersum/"
description: "Feersum – A PSGI engine for Perl based on EV/libev"
---

<p>Feersum – A PSGI engine for Perl based on EV/libev</p> <h2>SYNOPSIS</h2>
<pre><code>    use Feersum;
    my $ngn = Feersum-&gt;endjinn; # singleton
    $ngn-&gt;use_socket($io_socket);
    # register a PSGI handler
    $ngn-&gt;psgi_request_handler(sub {
        my $env = shift;
        return [200,
            ['Content-Type'=&gt;'text/plain'],
            ["You win one cryptosphere!\n"]];
    });
    # register a Feersum handler:
    $ngn-&gt;request_handler(sub {
        my $req = shift;
        my $t; $t = EV::timer 2, 0, sub {
            $req-&gt;send_response(
                200,
                ['Content-Type' =&gt; 'text/plain'],
                \"You win one cryptosphere!\n"
            );
            undef $t;
        };
    });</code></pre><h2>DESCRIPTION</h2>
<p>Feersum is an HTTP server built on EV. It fully supports the PSGI 1.03 spec including the &quot;psgi.streaming&quot; interface and is compatible with Plack. PSGI 1.1, which has yet to be published formally, is also supported. Feersum also has its own &quot;native&quot; interface which is similar in a lot of ways to PSGI, but is <b>not compatible</b> with PSGI or PSGI middleware.</p>
<p>Feersum uses a single-threaded, event-based programming architecture to scale and can handle many concurrent connections efficiently in both CPU and RAM. It skips doing a lot of sanity checking with the assumption that a &quot;front-end&quot; HTTP/HTTPS server is placed between it and the Internet.</p> <h3>How It Works</h3>
<p>All of the request-parsing and I/O marshalling is done using C or XS code. HTTP parsing is done by picohttpparser, which is the core of HTTP::Parser::XS. The network I/O is done via the libev library. This is made possible by &quot;EV::MakeMaker&quot;, which allows extension writers to link against the same libev that &quot;EV&quot; is using. This means that one can write an evented app using &quot;EV&quot; or AnyEvent from Perl that completely co-operates with the server's event loop.</p>
<p>Since the Perl &quot;app&quot; (handler) is executed in the same thread as the event loop, one need to be careful to not block this thread. Standard techniques include using AnyEvent or EV idle and timer watchers, using Coro to multitask, and using sub-processes to do heavy lifting (e.g. AnyEvent::Worker and AnyEvent::DBI).</p>
<p>Feersum also attempts to do as little copying of data as possible. Feersum uses the low-level &quot;writev&quot; system call to avoid having to copy data into a buffer. For response data, references to scalars are kept in order to avoid copying the string values (once the data is written to the socket, the reference is dropped and the data is garbage collected).</p>
<p>A trivial hello-world handler can process in excess of 5000 requests per second on a 4-core Intel(R) Xeon(R) E5335 @ 2.00GHz using TCPv4 on the loopback interface, OS Ubuntu 6.06LTS, Perl 5.8.7. Your mileage will likely vary.</p>
<p>For even faster results, Feersum can support very simple pre-forking (See feersum, Feersum::Runner or Plack::Handler::Feersum for details).</p> <h2>INTERFACE</h2>
<p>There are two handler interfaces for Feersum: The PSGI handler interface and the &quot;Feersum-native&quot; handler interface. The PSGI handler interface is fully PSGI 1.03 compatible and supports &quot;psgi.streaming&quot;. The &quot;psgix.input.buffered&quot; and &quot;psgix.io&quot; features of PSGI 1.1 are also supported. The Feersum-native handler interface is &quot;inspired by&quot; PSGI, but does some things differently for speed.</p>
<p>Feersum will use &quot;Transfer-Encoding: chunked&quot; for HTTP/1.1 clients and &quot;Connection: close&quot; streaming as a fallback. Technically &quot;Connection: close&quot; streaming isn't part of the HTTP/1.0 or 1.1 spec, but many browsers and agents support it anyway.</p>
<p>Currently POST/PUT does not stream input, but <b>read()</b> can be called on &quot;psgi.input&quot; to get the body (which has been buffered up before the request callback is called and therefore will never block). Likely read() will change to raise EAGAIN responses and allow for a callback to be registered on the arrival of more data. (The &quot;psgix.input.buffered&quot; env var is set to reflect this).</p> <h3>PSGI interface</h3>
<p>Feersum fully supports the PSGI 1.03 spec including &quot;psgi.streaming&quot;.</p>
<p>See also Plack::Handler::Feersum, which provides a way to use Feersum with plackup and Plack::Runner.</p>
<p>Call psgi_request_handler($app) to register $app as a PSGI handler.</p>

<pre>    my $app = do $filename;
    Feersum-&gt;endjinn-&gt;psgi_request_handler($app);
</pre>
<p>The env hash passed in will always have the following keys in addition to dynamic ones:</p>

<pre>    psgi.version      =&gt; [1,0],
    psgi.nonblocking  =&gt; 1,
    psgi.multithread  =&gt; '', # i.e. false
    psgi.multiprocess =&gt; '',
    psgi.streaming    =&gt; 1,
    psgi.errors       =&gt; \*STDERR,
    SCRIPT_NAME       =&gt; &quot;&quot;,
</pre>
<p>Feersum adds these extensions (see below for info)</p>

<pre>    psgix.input.buffered   =&gt; 1,
    psgix.output.buffered  =&gt; 1,
    psgix.body.scalar_refs =&gt; 1,
    psgix.output.guard     =&gt; 1,
    psgix.io               =&gt; \$magical_io_socket,
</pre>
<p>Note that SCRIPT_NAME is always blank (but defined). PATH_INFO will contain the path part of the requested URI.</p>
<p>For requests with a body (e.g. POST) &quot;psgi.input&quot; will contain a valid file-handle. Feersum currently passes &quot;undef&quot; for psgi.input when there is no body to avoid unnecessary work.</p>

<pre>    my $r = delete $env-&gt;{'psgi.input'};
    $r-&gt;read($body, $env-&gt;{CONTENT_LENGTH});
    # optional: choose to stop receiving further input, discard buffers:
    $r-&gt;close();
</pre>
<p>The &quot;psgi.streaming&quot; interface is fully supported, including the writer-object &quot;poll_cb&quot; callback feature defined in PSGI 1.03. <b>Note that</b> <b>poll_cb is removed from the preliminary PSGI 1.1 spec</b>. Feersum calls the poll_cb callback after all data has been flushed out and the socket is write-ready. The data is buffered until the callback returns at which point it will be immediately flushed to the socket.</p>

<pre>    my $app = sub {
        my $env = shift;
        return sub {
            my $respond = shift;
            my $w = $respond-&gt;([
                200, ['Content-Type' =&gt; 'application/json']
            ]);
            my $n = 0;
            $w-&gt;poll_cb(sub {
                $_[0]-&gt;write(get_next_chunk());
                # will also unset the poll_cb:
                $_[0]-&gt;close if ($n++ &gt;= 100);
            });
        };
    };
</pre>
<p>Note that &quot;$w-&gt;close()&quot; will be called when the last reference to the writer is dropped.</p> <h3>PSGI extensions</h3>
<dl> 
<dt>psgix.body.scalar_refs</dt> 
<dd>Scalar refs in the response body are supported, and is indicated as an via the <b>psgix.body.scalar_refs</b> env variable. Passing by reference is <b>significantly</b> faster than copying a value onto the return stack or into an array. It's also very useful when broadcasting a message to many connected clients. This is a Feersum-native feature exposed to PSGI apps; very few other PSGI handlers will support this.</dd> 
<dt>psgix.output.buffered</dt> 
<dd>Calls to &quot;$w-&gt;write()&quot; will never block. This behaviour is indicated by <b>psgix.output.buffered</b> in the PSGI env hash.</dd> 
<dt>psgix.input.buffered</dt> 
<dd>&quot;psgix.input.buffered&quot; is defined as part of PSGI 1.1. It means that calls to read on the input handle will never block because the complete input has been buffered in some way. <p>Feersum currently buffers the entire input in memory calling the callback.</p> <p><b>Feersum's input behaviour MAY eventually change to not be</b> <b>psgix.input.buffered!</b> Likely, a poll_cb() method similar to how the writer handle works could be registered to have input &quot;pushed&quot; to the app.</p> </dd> 
<dt>psgix.output.guard</dt> 
<dd>The streaming responder has a response_guard() method that can be used to attach a guard to the request. When the request completes (all data has been written to the socket and the socket has been closed) the guard will trigger. This is an alternate means to doing a &quot;write completion&quot; callback via poll_cb() that should be more efficient. An analogy is the &quot;on_drain&quot; handler in AnyEvent::Handle. <p>A &quot;guard&quot; in this context is some object that will do something interesting in its DESTROY/DEMOLISH method. For example, Guard.</p> </dd> 
<dt>psgix.io</dt> 
<dd>The raw socket extension <b>psgix.io</b> is provided in order to support Web::Hippie and websockets. &quot;psgix.io&quot; is defined as part of PSGI 1.1. To obtain the IO::Socket corresponding to this connection, read this environment variable. <p>The underlying file descriptor will have &quot;O_NONBLOCK&quot;, &quot;TCP_NODELAY&quot;, &quot;SO_OOBINLINE&quot; enabled and &quot;SO_LINGER&quot; disabled.</p> <p>PSGI apps <b>MUST</b> use a &quot;psgi.streaming&quot; response so that Feersum doesn't try to flush and close the connection. Additionally, the &quot;respond&quot; parameter to the streaming callback <b>MUST NOT</b> be called for the same reason.</p>  <pre>    my $env = shift;
    return sub {
        my $fh = $env-&gt;{'psgix.io'};
        syswrite $fh,
    };
    </pre> </dd>
</dl> <h3>The Feersum-native interface</h3>
<p>The Feersum-native interface is inspired by PSGI, but is inherently <b>incompatible</b> with it. Apps written against this API will not work as a PSGI app.</p>
<p><b>This interface may have removals and is not stable until Feersum reaches</b> <b>version 1.0</b>, at which point the interface API will become stable and will only change for bug fixes or new additions. The &quot;stable&quot; and will retain backwards compatibility until at least the next major release.</p>
<p>The main entry point is a sub-ref passed to &quot;request_handler&quot;. This sub is passed a reference to an object that represents an HTTP connection. Currently the request_handler is called during the &quot;check&quot; and &quot;idle&quot; phases of the EV event loop. The handler is always called after request headers have been read. Currently, the handler will <b>only</b> be called after a full request entity has been received for POST/PUT/etc.</p>
<p>The simplest way to send a response is to use &quot;send_response&quot;:</p>

<pre>    my $req = shift;
    $req-&gt;send_response(200, \@headers, [&quot;body &quot;, \&quot;parts&quot;]);
</pre>
<p>Or, if the app has everything packed into a single scalar already, just pass it in by reference.</p>

<pre>    my $req = shift;
    $req-&gt;send_response(200, \@headers, \&quot;whole body&quot;);
</pre>
<p>Both of the above will generate &quot;Content-Length&quot; header (replacing any that were pre-defined in @headers).</p>
<p>An environment hash is easy to obtain, but is a method call instead of a parameter to the callback. (In PSGI, there is no $req object; the env hash is the first parameter to the callback). The hash contains the same items as it would for a PSGI handler (see above for those).</p>

<pre>    my $req = shift;
    my $env = $req-&gt;env();
</pre>
<p>To read input from a POST/PUT, use the &quot;psgi.input&quot; item of the env hash.</p>

<pre>    if ($req-&gt;{REQUEST_METHOD} eq 'POST') {
        my $body = '';
        my $r = delete $env-&gt;{'psgi.input'};
        $r-&gt;read($body, $env-&gt;{CONTENT_LENGTH});
        # optional:
        $r-&gt;close();
    }
</pre>
<p>Starting a response in stream mode enables the write() method (which really acts more like a buffered 'print'). Calls to write() will never block.</p>

<pre>    my $req = shift;
    my $w = $req-&gt;start_streaming(200, \@headers);
    $w-&gt;write(\&quot;this is a reference to some shared chunk\n&quot;);
    $w-&gt;write(&quot;regular scalars are OK too\n&quot;);
    $w-&gt;close(); # close off the stream
</pre>
<p>The writer object supports &quot;poll_cb&quot; as also specified in PSGI 1.03. Feersum will call the callback only when all data has been flushed out at the socket level. Use close() or unset the handler (&quot;$w-&gt;poll_cb(undef)&quot;) to stop the callback from getting called.</p>

<pre>    my $req = shift;
    my $w = $req-&gt;start_streaming(
        &quot;200 OK&quot;, ['Content-Type' =&gt; 'application/json']);
    my $n = 0;
    $w-&gt;poll_cb(sub {
        # $_[0] is a copy of $w so a closure doesn't need to be made
        $_[0]-&gt;write(get_next_chunk());
        $_[0]-&gt;close if ($n++ &gt;= 100);
    });
</pre>
<p>Note that &quot;$w-&gt;close()&quot; will be called when the last reference to the writer is dropped.</p> <h2>METHODS</h2>
<p>These are methods on the global Feersum singleton.</p>
<dl> 
<dt>new()</dt> 
 
<dt>endjinn()</dt> 
<dd>Returns the &quot;Feersum&quot; singleton. Takes no parameters.</dd> 
<dt>use_socket($sock)</dt> 
<dd>Use the file-descriptor attached to a listen-socket to accept connections. <p>TLS sockets are <b>NOT</b> supported nor are they detected. Feersum needs to use the socket at a low level and will ignore any encryption that has been established (data is always sent in the clear). The intented use of Feersum is over localhost-only sockets.</p> <p>A reference to $sock is kept as &quot;Feersum-&gt;endjinn-&gt;{socket}&quot;.</p> </dd> 
<dt>accept_on_fd($fileno)</dt> 
<dd>Use the specified fileno to accept connections. May be used as an alternative to &quot;use_socket&quot;.</dd> 
<dt>unlisten()</dt> 
<dd>Stop listening to the socket specified by use_socket or accept_on_fd.</dd> 
<dt>&quot;request_handler(sub { my $req = shift; ... })&quot;</dt> 
<dd>Sets the global request handler. Any previous handler is replaced. <p>The handler callback is passed a Feersum::Connection object.</p> <p><b>Subject to change</b>: if the request has an entity body then the handler will be called <b>only</b> after receiving the body in its entirety. The headers *must* specify a Content-Length of the body otherwise the request will be rejected. The maximum size is hard coded to 2147483647 bytes (this may be considered a bug).</p> </dd> 
<dt>&quot;psgi_request_handler(sub { my $env = shift; ... })&quot;</dt> 
<dd>Like request_handler, but assigns a PSGI handler instead.</dd> 
<dt>read_timeout()</dt> 
 
<dt>read_timeout($duration)</dt> 
<dd>Get or set the global read timeout. <p>Feersum will wait about this long to receive all headers of a request (within the tollerances provided by libev). If an entity body is part of the request (e.g. POST or PUT) it will wait this long between successful read() system calls.</p> </dd> 
<dt>&quot;graceful_shutdown(sub { .... })&quot;</dt> 
<dd>Causes Feersum to initiate a graceful shutdown of all outstanding connections. No new connections will be accepted. The reference to the socket provided in <b>use_socket()</b> is kept. <p>The sub parameter is a completion callback. It will be called when all connections have been flushed and closed. This allows one to do something like this:</p>  <pre>    my $cv = AE::cv;
    my $death = AE::timer 2.5, 0, sub {
        fail &quot;SHUTDOWN TOOK TOO LONG&quot;;
        exit 1;
    };
    Feersum-&gt;endjinn-&gt;graceful_shutdown(sub {
        pass &quot;all gracefully shut down, supposedly&quot;;
        undef $death;
        $cv-&gt;send;
    });
    $cv-&gt;recv;
    </pre> </dd> 
<dt>&quot;DIED&quot;</dt> 
<dd>Not really a method so much as a static function. Works similar to EV's/AnyEvent's error handler. <p>To install a handler:</p>  <pre>    no strict 'refs';
    *{'Feersum::DIED'} = sub { warn &quot;nuts $_[0]&quot; };
    </pre> <p>Will get called for any errors that happen before the request handler callback is called, when the request handler callback throws an exception and potentially for other not-in-a-request-context errors.</p> <p>It will not get called for read timeouts that occur while waiting for a complete header (and also, until Feersum supports otherwise, time-outs while waiting for a request entity body).</p> <p>Any exceptions thrown in the handler will generate a warning and not propagated.</p> </dd> 
<dt>&quot;set_server_name_and_port($host,$port)&quot;</dt> 
<dd>Override Feersum's notion of what SERVER_HOST and SERVER_PORT should be.</dd> 
<dt>set_keepalive($bool)</dt> 
<dd>Override Feersum's default keepalive behavior.</dd>
</dl> <h2>GRITTY DETAILS</h2> <h3>Compile Time Options</h3>
<p>There are a number of constants at the top of Feersum.xs. If you change any of these, be sure to note that in any bug reports.</p>
<dl> 
<dt>MAX_HEADERS</dt> 
<dd>Defaults to 64. Controls how many headers can be present in an HTTP request. <p>If a request exceeds this limit, a 400 response is given and the app handler does not run.</p> </dd> 
<dt>MAX_HEADER_NAME_LEN</dt> 
<dd>Defaults to 128. Controls how long the name of each header can be. <p>If a request exceeds this limit, a 400 response is given and the app handler does not run.</p> </dd> 
<dt>MAX_BODY_LEN</dt> 
<dd>Defaults to ~2GB. Controls how large the body of a POST/PUT/etc. can be when that request has a &quot;Content-Length&quot; header. <p>If a request exceeds this limit, a 413 response is given and the app handler does not run.</p> <p>See also BUGS</p> </dd> 
<dt>READ_BUFSZ</dt> 
 
<dt>READ_INIT_FACTOR</dt> 
 
<dt>READ_GROW_FACTOR</dt> 
<dd>READ_BUFSZ defaults to 4096, READ_INIT_FACTOR 2 and READ_GROW_FACTOR 8. <p>Together, these tune how data is read for a request.</p> <p>Read buffers start out at READ_INIT_FACTOR * READ_BUFSZ bytes. If another read is needed and the buffer is under READ_BUFSZ bytes then the buffer gets an additional READ_GROW_FACTOR * READ_BUFSZ bytes. The trade-off with the grow factor is memory usage vs. system calls.</p> </dd> 
<dt>AUTOCORK_WRITES</dt> 
<dd>Controls how response data is written to sockets. If enabled (the default) the event loop is used to wait until the socket is writable, otherwise a write is performed immediately. In either case, non-blocking writes are used. Using the event loop is &quot;nicer&quot; but perhaps introduces latency, hence this option.</dd> 
<dt>KEEPALIVE_CONNECTION</dt> 
<dd>Controls support of keepalive connections. Default is false. If enabled or set via Feersum-&gt;<b>set_keepalive</b>(1), then &quot;Connection: keep-alive&quot; for HTTP/1.0 and &quot;Connection: close&quot; for HTTP/1.1 are acknowledged.</dd> 
<dt>READ_TIMEOUT</dt> 
<dd>Controls read timeout. Default is 5.0 sec. It is also an keepalive timeout.</dd> 
<dt>FEERSUM_IOMATRIX_SIZE</dt> 
<dd>Controls the size of the main write-buffer structure in Feersum. Making this value lower will use slightly less memory per connection at the cost of speed (and vice-versa for raising the value). The effect is most noticeable when you're app is making a lot of sparce writes. The default of 64 generally keeps usage under 4k per connection on full 64-bit platforms when you take into account the other connection and request structures. <p><b>NOTE</b>: FEERSUM_IOMATRIX_SIZE cannot exceed your OS's defined IOV_MAX or UIO_MAXIOV constant. Solaris defines IOV_MAX to be 16, making it the default on that platform. Linux and OSX seem to set this at 1024.</p> </dd> 
<dt>FEERSUM_STEAL</dt> 
<dd>For non-threaded perls &gt;= 5.12.0, this defaults to enabled. <p>When enabled, Feersum will &quot;steal&quot; the contents of temporary lexical scalars used for response bodies. The scalars become &quot;undef&quot; as a result, but due to them being temps they likely aren't used again anyway. Stealing saves the time and memory needed to make a copy of that scalar, resulting in a mild to moderate performance boost.</p> <p>This egregious hack only extends to non-magical, string, &quot;PADTMP&quot; scalars.</p> <p>If it breaks for your new version of perl, please send stash a note (or a pull request!) on github.</p> <p>Worth noting is that a similar zero-copy effect can be achieved by using the &quot;psgix.body.scalar_refs&quot; feature.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs using http://github.com/stash/Feersum/issues/</p>
<p>Currently there's no way to limit the request entity length of a <b>streaming</b> POST/PUT/etc. This could lead to a DoS attack on a Feersum server. Suggested remedy is to only run Feersum behind some other web server and to use that to limit the entity size.</p>
<p>Although not explicitly a bug, the following may cause undesirable behavior. Feersum will have set SIGPIPE to be ignored by the time your handler gets called. If your handler needs to detect SIGPIPE, be sure to do a &quot;local $SIG{PIPE} = ...&quot; (perlipc) to make it active just during the necessary scope.</p> <h2>SEE ALSO</h2>
<p>http://en.wikipedia.org/wiki/Feersum_Endjinn</p>
<p>Feersum Git: &quot;http://github.com/stash/Feersum&quot; &quot;git://github.com/stash/Feersum.git&quot;</p>
<p>picohttpparser Git: &quot;http://github.com/kazuho/picohttpparser&quot; &quot;git://github.com/kazuho/picohttpparser.git&quot;</p> <h2>AUTHOR</h2>
<p>Jeremy Stashewsky, &quot;stash@cpan.org&quot;</p> <h2>THANKS</h2>
<p>Tatsuhiko Miyagawa for PSGI and Plack.</p>
<p>Marc Lehmann for EV and AnyEvent (not to mention JSON::XS and Coro).</p>
<p>Kazuho Oku for picohttpparser.</p>
<p>Luke Closs (lukec), Scott McWhirter (konobi), socialtexters and van.pm for initial feedback and ideas. Audrey Tang and Graham Termarsch for XS advice.</p>
<p>Hans Dieter Pearcey (confound) for docs and packaging guidance.</p>
<p>For bug reports: Chia-liang Kao (clkao), Lee Aylward (leedo)</p>
<p>Audrey Tang (au) for flash socket policy support.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2011 by Jeremy Stashewsky</p>
<p>Portions Copyright (C) 2010 Socialtext Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
<p>picohttpparser is Copyright 2009 Kazuho Oku. It is released under the same terms as Perl itself.</p>
