---
title: "HTTP::Server::Simple::PSGI(3)"
name: "http-server-simple-psgi"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-server-simple-psgi/"
description: "HTTP::Server::Simple::PSGI – PSGI handler for HTTP::Server::Simple"
---

<p>HTTP::Server::Simple::PSGI – PSGI handler for HTTP::Server::Simple</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Server::Simple::PSGI;
    my $server = HTTP::Server::Simple::PSGI-&gt;new($port);
    $server-&gt;host($host);
    $server-&gt;app($app);
    $server-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Server::Simple::PSGI is a HTTP::Server::Simple based HTTP server that can run PSGI applications. This module only depends on HTTP::Server::Simple, which itself doesn't depend on any non-core modules so it's best to be used as an embedded web server.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno</p>
<p>Kazuhiro Osawa</p>
<p>Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>This module is licensed under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>HTTP::Server::Simple, Plack, HTTP::Server::PSGI</p>
