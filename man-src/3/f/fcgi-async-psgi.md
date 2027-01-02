---
title: "FCGI::Async::PSGI(3)"
name: "fcgi-async-psgi"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fcgi-async-psgi/"
description: "\"FCGI::Async::PSGI\" – use \"PSGI\" applications with \"FCGI::Async\""
---

<p>&quot;FCGI::Async::PSGI&quot; – use &quot;PSGI&quot; applications with &quot;FCGI::Async&quot;</p> <h2>SYNOPSIS</h2>
<pre><code> use FCGI::Async::PSGI;
 use IO::Async::Loop;
 my $loop = IO::Async::Loop-&gt;new;
 my $fcgi = FCGI::Async::PSGI-&gt;new(
    port =&gt; 12345,
    app =&gt; sub {
       my $env = shift;
       return [
          200,
          [ "Content-Type" =&gt; "text/plain" ],
          [ "Hello, world!" ],
       ];
    },
 );
 $loop-&gt;add( $fcgi );
 $loop-&gt;loop_forever;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of FCGI::Async allows a FastCGI responder to use a PSGI application to respond to requests. It acts as a gateway between the FastCGI connection from the webserver, and the &quot;PSGI&quot; application. Aside from the use of &quot;PSGI&quot; instead of the &quot;on_request&quot; callback, this class behaves similarly to &quot;FCGI::Async&quot;.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>app =&gt; CODE</dt> 
<dd>Reference to the actual &quot;PSGI&quot; application to use for responding to requests</dd>
</dl> <h2>PSGI ENVIRONMENT</h2>
<p>The following extra keys are supplied to the environment of the &quot;PSGI&quot; app:</p>
<dl> 
<dt>&quot;fcgi.async&quot;</dt> 
<dd>The &quot;FCGI::Async::PSGI&quot; object serving the request</dd> 
<dt>&quot;fcgi.async.req&quot;</dt> 
<dd>The FCGI::Async::Request object representing this particular request</dd> 
<dt>&quot;io.async.loop&quot;</dt> 
<dd>The IO::Async::Loop object that the &quot;FCGI::Async::PSGI&quot; object is a member of. This is also provided as &quot;fcgi.async.loop&quot; for backward-compatibility with version 0.21, but at some point will be removed.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>PSGI - Perl Web Server Gateway Interface Specification</li> <li>Plack::Handler::FCGI::Async - FastCGI handler for Plack using FCGI::Async</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
