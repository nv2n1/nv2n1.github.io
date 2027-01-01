---
title: "Plack::HTTPParser(3)"
name: "plack-httpparser"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-httpparser/"
description: "Plack::HTTPParser – Parse HTTP headers"
---

<p>Plack::HTTPParser – Parse HTTP headers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::HTTPParser qw(parse_http_request);
  my $ret = parse_http_request($header_str, \%env);
  # see HTTP::Parser::XS docs</code></pre><h2>DESCRIPTION</h2>
<p>Plack::HTTPParser is a wrapper class to dispatch &quot;parse_http_request&quot; to Kazuho Oku's XS based HTTP::Parser::XS or pure perl fallback based on David Robins HTTP::Parser.</p>
<p>If you want to force the use of the slower pure perl version even if the fast XS version is available, set the environment variable &quot;PLACK_HTTP_PARSER_PP&quot; to 1.</p> <h2>SEE ALSO</h2>
<p>HTTP::Parser::XS HTTP::Parser</p>
