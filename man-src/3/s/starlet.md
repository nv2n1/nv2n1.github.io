---
title: "Starlet(3)"
name: "starlet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-starlet/"
description: "Starlet – a simple, high-performance PSGI/Plack HTTP server"
---

<p>Starlet – a simple, high-performance PSGI/Plack HTTP server</p> <h2>SYNOPSIS</h2>
<pre><code>  % start_server --port=80 -- plackup -s Starlet [options] your-app.psgi
  or if you do not need hot deploy,
  % plackup -s Starlet --port=80 [options] your-app.psgi</code></pre><h2>DESCRIPTION</h2>
<p>Starlet is a standalone HTTP/1.1 web server, formerly known as Plack::Server::Standalone::Prefork and Plack::Server::Standalone::Prefork::Server::Starter.</p>
<p>The server supports following features, and is suitable for running HTTP application servers behind a reverse proxy.</p>
<p>- prefork and graceful shutdown using Parallel::Prefork</p>
<p>- hot deploy using Server::Starter</p>
<p>- fast HTTP processing using HTTP::Parser::XS (optional)</p> <h2>COMMAND LINE OPTIONS</h2>
<p>In addition to the options supported by plackup, Starlet accepts following options(s).</p> <h3>--max-workers=#</h3>
<p>number of worker processes (default: 10)</p> <h3>--timeout=#</h3>
<p>seconds until timeout (default: 300)</p> <h3>--keepalive-timeout=#</h3>
<p>timeout for persistent connections (default: 2)</p> <h3>--max-keepalive-reqs=#</h3>
<p>max. number of requests allowed per single persistent connection. If set to one, persistent connections are disabled (default: 1)</p> <h3>--max-reqs-per-child=#</h3>
<p>max. number of requests to be handled before a worker process exits (default: 100)</p> <h3>--min-reqs-per-child=#</h3>
<p>if set, randomizes the number of requests handled by a single worker process between the value and that supplied by &quot;--max-reqs-per-chlid&quot; (default: none)</p> <h3>--spawn-interval=#</h3>
<p>if set, worker processes will not be spawned more than once than every given seconds. Also, when SIGHUP is being received, no more than one worker processes will be collected every given seconds. This feature is useful for doing a &quot;slow-restart&quot;. See http://blog.kazuhooku.com/2011/04/web-serverstarter-parallelprefork.html for more information. (default: none)</p> <h3>--child-exit=s</h3>
<p>the subroutine code to be executed right before a child process exits. e.g. &quot;--child-exit='sub { POSIX::_exit(0) }'&quot;. (default: none)</p> <h2>Extensions to PSGI</h2> <h3>psgix.informational</h3>
<p>Starlets exposes a callback named &quot;psgix.informational&quot; that can be used for sending an informational response. The callback accepts two arguments, the first argument being the status code and the second being an arrayref of the headers to be sent. Example below sends an 103 response before processing the request to build a final response.</p>

<pre>  sub {
      my $env = shift;
      $env[&quot;psgix.informational&quot;}-&gt;(103, [
        'link' =&gt; '&lt;/style.css&gt;; rel=preload'
      ]);
      my $resp = ... application logic ...
      $resp;
  }
</pre> <h2>NOTES</h2>
<p>Starlet is designed and implemented to be simple, secure and fast, especially for running as an HTTP application server running behind a reverse proxy. It only depends on a minimal number of well-designed (and well-focused) modules.</p> <h2>SEE ALSO</h2>
<p>Parallel::Prefork Starman Server::Starter</p> <h2>AUTHOR</h2>
<p>Kazuho Oku</p>
<p>miyagawa</p>
<p>kazeburo</p>
<p>Tomohiro Takezawa</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
