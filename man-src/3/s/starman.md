---
title: "Starman(3)"
name: "starman"
section: "3"
letter: "s"
url: "/docs/linux/man/3-starman/"
description: "Starman – High-performance preforking PSGI/Plack web server"
---

<p>Starman – High-performance preforking PSGI/Plack web server</p> <h2>SYNOPSIS</h2>
<pre><code>  # Run app.psgi with the default settings
  &gt; starman
  # run with Server::Starter
  &gt; start_server --port 127.0.0.1:80 -- starman --workers 32 myapp.psgi
  # UNIX domain sockets
  &gt; starman --listen /tmp/starman.sock</code></pre><p>Read more options and configurations by running `perldoc starman` (lower-case s).</p><h2>DESCRIPTION</h2>
<p>Starman is a PSGI perl web server that has unique features such as:</p>
<dl> 
<dt>High Performance</dt> 
<dd>Uses the fast XS/C HTTP header parser</dd> 
<dt>Preforking</dt> 
<dd>Spawns workers preforked like most high performance UNIX servers do. Starman also reaps dead children and automatically restarts the worker pool.</dd> 
<dt>Signals</dt> 
<dd>Supports &quot;HUP&quot; for graceful worker restarts, and &quot;TTIN&quot;/&quot;TTOU&quot; to dynamically increase or decrease the number of worker processes, as well as &quot;QUIT&quot; to gracefully shutdown the worker processes.</dd> 
<dt>Superdaemon aware</dt> 
<dd>Supports Server::Starter for hot deploy and graceful restarts.</dd> 
<dt>Multiple interfaces and UNIX Domain Socket support</dt> 
<dd>Able to listen on multiple interfaces including UNIX sockets.</dd> 
<dt>Small memory footprint</dt> 
<dd>Preloading the applications with &quot;--preload-app&quot; command line option enables copy-on-write friendly memory management. Also, the minimum memory usage Starman requires for the master process is 7MB and children (workers) is less than 3.0MB.</dd> 
<dt>PSGI compatible</dt> 
<dd>Can run any PSGI applications and frameworks</dd> 
<dt>HTTP/1.1 support</dt> 
<dd>Supports chunked requests and responses, keep-alive and pipeline requests.</dd> 
<dt>UNIX only</dt> 
<dd>This server does not support Win32.</dd>
</dl> <h2>PERFORMANCE</h2>
<p>Here's a simple benchmark using &quot;Hello.psgi&quot;.</p>

<pre>  -- server: Starman (workers=10)
  Requests per second:    6849.16 [#/sec] (mean)
  -- server: Twiggy
  Requests per second:    3911.78 [#/sec] (mean)
  -- server: AnyEvent::HTTPD
  Requests per second:    2738.49 [#/sec] (mean)
  -- server: HTTP::Server::PSGI
  Requests per second:    2218.16 [#/sec] (mean)
  -- server: HTTP::Server::PSGI (workers=10)
  Requests per second:    2792.99 [#/sec] (mean)
  -- server: HTTP::Server::Simple
  Requests per second:    1435.50 [#/sec] (mean)
  -- server: Corona
  Requests per second:    2332.00 [#/sec] (mean)
  -- server: POE
  Requests per second:    503.59 [#/sec] (mean)
</pre>
<p>This benchmark was processed with &quot;ab -c 10 -t 1 -k&quot; on MacBook Pro 13&quot; late 2009 model on Mac OS X 10.6.2 with perl 5.10.0. YMMV.</p> <h2>NOTES</h2>
<p>Because Starman runs as a preforking model, it is not recommended to serve the requests directly from the internet, especially when slow requesting clients are taken into consideration. It is suggested to put Starman workers behind the frontend servers such as nginx, and use HTTP proxy with TCP or UNIX sockets.</p> <h2>PSGI EXTENSIONS</h2> <h3>psgix.informational</h3>
<p>Starman exposes a callback named &quot;psgix.informational&quot; that can be used for sending an informational response. The callback accepts two arguments, the first argument being the status code and the second being an arrayref of the headers to be sent. Example below sends an 103 Early Hints response before processing the request to build a final response.</p>

<pre>    sub {
        my $env = shift;
        $env-&gt;{'psgix.informational'}-&gt;( 103, [
            &quot;Link&quot; =&gt; &quot;&lt;/style.css&gt;; rel=preload&quot;
        ] );
        my $rest = ...
        $resp;
    }
</pre> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Andy Grundman wrote Catalyst::Engine::HTTP::Prefork, which this module is heavily based on.</p>
<p>Kazuho Oku wrote Net::Server::SS::PreFork that makes it easy to add Server::Starter support to this software.</p>
<p>The &quot;psgix.informational&quot; callback comes from Starlet by Kazuho Oku.</p> <h2>COPYRIGHT</h2>
<p>Tatsuhiko Miyagawa, 2010-</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Plack Catalyst::Engine::HTTP::Prefork Net::Server::PreFork</p>
