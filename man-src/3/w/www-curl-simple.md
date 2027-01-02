---
title: "WWW::Curl::Simple(3)"
name: "www-curl-simple"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-curl-simple/"
description: "WWW::Curl::Simple – A Simpler interface to WWW::Curl"
---

<p>WWW::Curl::Simple – A Simpler interface to WWW::Curl</p> <h2>VERSION</h2>
<p>version 0.100191</p> <h2>SYNOPSIS</h2>
<pre><code>    my $curl = WWW::Curl::Simple-&gt;new();
    my $res  = $curl-&gt;get('http://www.google.com/');</code></pre><h2>ATTRIBUTES</h2> <h3>timeout / timeout_ms</h3>
<p>Sets the timeout of individual requests, in seconds or milliseconds.</p> <h3>max_redirects</h3>
<p>Sets the maximum number of redirects that should be transparently followed. Set this to 0 if you don't want to follow redirects. Default: 5.</p> <h3>check_ssl_certs</h3>
<p>Specifies whether the underlying Curl library should check SSL certificates when making https requests. Defaults to 1 (i.e. do check certs, to err on safe side).</p> <h3>ssl_cert_bundle</h3>
<p>Specifies the bundle to look for CA certificates in. Leave blank for system default, which should work if your libcurl is properly compiled.</p> <h3>connection_timeout /connection_timeout_ms</h3>
<p>Sets the timeout of the connect phase of requests, in seconds or milliseconds.</p> <h3>fatal</h3>
<p>Defaults to true, but if set to false, it will make failure in multi-requests warn instead of die.</p> <h2>METHODS</h2> <h3>request($req)</h3>
<p>$req should be a HTTP::Request object.</p>
<p>If you have a URI string or object, look at the &quot;get&quot; method instead. Returns a WWW::Curl::Simple::Request object.</p> <h3>get($uri || URI)</h3>
<p>Accepts one parameter, which should be a reference to a URI object or a string representing a URI. Returns a HTTP::Response object.</p> <h3>post($uri || URI, $form)</h3>
<p>Creates a HTTP::Request of type POST to $uri, which can be a string or a URI object, and sets the form of the request to $form. See HTTP::Request for more information on the format of $form.</p> <h3>add_request($req)</h3>
<p>Adds $req (a HTTP::Request object) to the list of URLs to fetch. Returns a WWW::Curl::Simple::Request object.</p> <h3>register($req)</h3>
<p>An alias for &quot;add_request&quot;.</p> <h3>has_request $request</h3>
<p>Will return true if $request is one of the object's requests.</p> <h3>delete_request $req</h3>
<p>Removes $req from the object's list of requests.</p> <h3>perform</h3>
<p>Does all the requests added with &quot;add_request&quot; and returns a list of WWW::Curl::Simple::Request objects.</p> <h3>wait</h3>
<p>This method is here to provide an easier transition from LWP::Parallel::UserAgent. It is by no means a drop in replacement, but using &quot;wait&quot; instead of &quot;perform&quot; makes the return value more like that of LWP::UA.</p> <h2>AUTHOR</h2>
<p>Andreas Marienborg &lt;andremar@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Bjørn-Olav Strand &lt;bo@startsiden.no&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Marcus Ramberg &lt;marcus@nordaaker.com&gt;</li> <li>Neil Bowers &lt;neil@bowers.com&gt;</li> <li>chromatic &lt;chromatic@wgz.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Andreas Marienborg.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
