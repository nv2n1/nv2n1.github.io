---
title: "Plack::LWPish(3)"
name: "plack-lwpish"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-lwpish/"
description: "Plack::LWPish – HTTP::Request/Response compatible interface with HTTP::Tiny backend"
---

<p>Plack::LWPish – HTTP::Request/Response compatible interface with HTTP::Tiny backend</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::LWPish;
  my $request = HTTP::Request-&gt;new(GET =&gt; 'http://perl.com/');
  my $ua = Plack::LWPish-&gt;new;
  my $res = $ua-&gt;request($request); # returns HTTP::Response</code></pre><h2>DESCRIPTION</h2>
<p>This module is an adapter object that implements one method, &quot;request&quot; that acts like LWP::UserAgent's request method i.e. takes HTTP::Request object and returns HTTP::Response object.</p>
<p>This module is used solely inside Plack::Test::Suite and Plack::Test::Server, and you are recommended to take a look at HTTP::Thin if you would like to use this outside Plack.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>HTTP::Thin HTTP::Tiny LWP::UserAgent</p>
