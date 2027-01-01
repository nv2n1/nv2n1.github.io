---
title: "HTTP::Message::PSGI(3)"
name: "http-message-psgi"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-message-psgi/"
description: "HTTP::Message::PSGI – Converts HTTP::Request and HTTP::Response from/to PSGI env and response"
---

<p>HTTP::Message::PSGI – Converts HTTP::Request and HTTP::Response from/to PSGI env and response</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTTP::Message::PSGI;
  # $req is HTTP::Request, $res is HTTP::Response
  my $env = req_to_psgi($req);
  my $res = res_from_psgi([ $status, $headers, $body ]);
  # Adds methods to HTTP::Request/Response class as well
  my $env = $req-&gt;to_psgi;
  my $res = HTTP::Response-&gt;from_psgi([ $status, $headers, $body ]);</code></pre><h2>DESCRIPTION</h2>
<p>HTTP::Message::PSGI gives you convenient methods to convert an HTTP::Request object to a PSGI env hash and convert a PSGI response arrayref to a HTTP::Response object.</p>
<p>If you want the other way around, see Plack::Request and Plack::Response.</p> <h2>METHODS</h2>
<dl> 
<dt>req_to_psgi</dt> 
<dd> <pre>  my $env = req_to_psgi($req [, $key =&gt; $val ... ]);
    </pre> <p>Converts a HTTP::Request object into a PSGI env hash reference.</p> </dd> 
<dt>HTTP::Request::to_psgi</dt> 
<dd> <pre>  my $env = $req-&gt;to_psgi;
    </pre> <p>Same as &quot;req_to_psgi&quot; but an instance method in HTTP::Request.</p> </dd> 
<dt>res_from_psgi</dt> 
<dd> <pre>  my $res = res_from_psgi([ $status, $headers, $body ]);
    </pre> <p>Creates a HTTP::Response object from a PSGI response array ref.</p> </dd> 
<dt>HTTP::Response-&gt;from_psgi</dt> 
<dd> <pre>  my $res = HTTP::Response-&gt;from_psgi([ $status, $headers, $body ]);
    </pre> <p>Same as &quot;res_from_psgi&quot;, but is a class method in HTTP::Response.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa</p> <h2>SEE ALSO</h2>
<p>HTTP::Request::AsCGI HTTP::Message Plack::Test</p>
