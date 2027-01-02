---
title: "Feersum::Connection(3)"
name: "feersum-connection"
section: "3"
letter: "f"
url: "/docs/linux/man/3-feersum-connection/"
description: "Feersum::Connection – HTTP connection encapsulation"
---

<p>Feersum::Connection – HTTP connection encapsulation</p> <h2>SYNOPSIS</h2>
<p>For a streaming response:</p><pre><code>    Feersum-&gt;endjinn-&gt;request_handler(sub {
        my $req = shift; # this is a Feersum::Connection object
        my $env = $req-&gt;env();
        my $w = $req-&gt;start_streaming(200, ['Content-Type' =&gt; 'text/plain']);
        # then immediately or after some time:
        $w-&gt;write("Ergrates ");
        $w-&gt;write(\"FTW.");
        $w-&gt;close();
    });</code></pre><p>For a response with a Content-Length header:</p><pre><code>    Feersum-&gt;endjinn-&gt;request_handler(sub {
        my $req = shift; # this is a Feersum::Connection object
        my $env = $req-&gt;env();
        $req-&gt;start_whole_response(200, ['Content-Type' =&gt; 'text/plain']);
        $req-&gt;write_whole_body(\"Ergrates FTW.");
    });</code></pre><h2>DESCRIPTION</h2>
<p>Encapsulates an HTTP connection to Feersum. It's roughly analogous to an &quot;Apache::Request&quot; or &quot;Apache2::Connection&quot; object, but differs significantly in functionality.</p>
<p>Until Keep-Alive functionality is supported (if ever) this means that a connection is <b>also</b> a request.</p>
<p>See Feersum for more examples on usage.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;my $env = $req-&gt;env()&quot;</dt> 
<dd>Obtain an environment hash. This hash contains the same entries as for a PSGI handler environment hash. See Feersum for details on the contents. <p>This is a method instead of a parameter so that future versions of Feersum can request a slice of the hash for speed.</p> </dd> 
<dt>&quot;my $w = $req-&gt;start_streaming($code, \@headers)&quot;</dt> 
<dd>A full HTTP header section is sent with &quot;Transfer-Encoding: chunked&quot; (or &quot;Connection: close&quot; for HTTP/1.0 clients). <p>Returns a &quot;Feersum::Connection::Writer&quot; handle which should be used to complete the response. See Feersum::Connection::Handle for methods.</p> </dd> 
<dt>&quot;$req-&gt;send_response($code, \@headers, $body)&quot;</dt> 
 
<dt>&quot;$req-&gt;send_response($code, \@headers, \@body)&quot;</dt> 
<dd>Respond with a full HTTP header (including &quot;Content-Length&quot;) and body. <p>Returns the number of bytes calculated for the body.</p> </dd> 
<dt>&quot;$req-&gt;force_http10&quot;</dt> 
 
<dt>&quot;$req-&gt;force_http11&quot;</dt> 
<dd>Force the response to use HTTP/1.0 or HTTP/1.1, respectively. <p>Normally, if the request was made with 1.1 then Feersum uses HTTP/1.1 for the response, otherwise HTTP/1.0 is used (this includes requests made with the HTTP &quot;0.9&quot; non-declaration).</p> <p>For streaming under HTTP/1.1 &quot;Transfer-Encoding: chunked&quot; is used, otherwise a &quot;Connection: close&quot; stream-style is used (with the usual non-guarantees about delivery). You may know about certain user-agents that support/don't-support T-E:chunked, so this is how you can override that.</p> <p>Supposedly clients and a lot of proxies support the &quot;Connection: close&quot; stream-style, see support in Varnish at http://www.varnish-cache.org/trac/ticket/400</p> </dd> 
<dt>&quot;$req-&gt;fileno&quot;</dt> 
<dd>The socket file-descriptor number for this connection.</dd> 
<dt>&quot;$req-&gt;response_guard($guard)&quot;</dt> 
<dd>Register a guard to be triggered when the response is completely sent and the socket is closed. A &quot;guard&quot; in this context is some object that will do something interesting in its DESTROY/DEMOLISH method. For example, Guard.</dd> 
<dt>&quot;my $env = $req-&gt;method&quot;</dt> 
<dd>req method (GET/POST..) (psgi REQUEST_METHOD)</dd> 
<dt>&quot;my $env = $req-&gt;uri&quot;</dt> 
<dd>full request uri (psgi REQUEST_URI)</dd> 
<dt>&quot;my $env = $req-&gt;protocol&quot;</dt> 
<dd>protocol (psgi SERVER_PROTOCOL)</dd> 
<dt>&quot;my $env = $req-&gt;path&quot;</dt> 
<dd>percent decoded request path (psgi PATH_INFO)</dd> 
<dt>&quot;my $env = $req-&gt;query&quot;</dt> 
<dd>request query (psgi QUERY_STRING)</dd> 
<dt>&quot;my $env = $req-&gt;content_length&quot;</dt> 
<dd>body content lenght (psgi CONTENT_LENGTH)</dd> 
<dt>&quot;my $env = $req-&gt;input&quot;</dt> 
<dd>input body handler (psgi.input), it is advised to close it after read is done</dd> 
<dt>&quot;my $env = $req-&gt;headers([normalization_style])&quot;</dt> 
<dd>an array of headers if form of [name, value, name, value, ...] <p>normalization_style is one of:</p> <p>0 - skip normalization (default) HEADER_NORM_LOCASE - &quot;content-type&quot; HEADER_NORM_UPCASE - &quot;CONTENT-TYPE&quot; HEADER_NORM_LOCASE_DASH - &quot;content_type&quot; HEADER_NORM_UPCASE_DASH - &quot;CONTENT_TYPE&quot; (like PSGI, but without &quot;HTTP_&quot; prefix)</p> <p>One can export these constants via c&lt;&lt;use Feersum 'HEADER_NORM_LOCASE'&gt;&gt;</p> </dd> 
<dt>&quot;my $value = $req-&gt;header(name)&quot;</dt> 
<dd>simple lookup for header value, name should be in lowercase, eg. 'content-type'</dd> 
<dt>&quot;my $env = $req-&gt;remote_address&quot;</dt> 
<dd>remote address (psgi REMOTE_ADDR)</dd> 
<dt>&quot;my $env = $req-&gt;remote_port&quot;</dt> 
<dd>remote port (psgi REMOTE_PORT)</dd>
</dl> <h2>AUTHOR</h2>
<p>Jeremy Stashewsky, &quot;stash@cpan.org&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2010 by Jeremy Stashewsky &amp; Socialtext Inc.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.7 or, at your option, any later version of Perl 5 you may have available.</p>
