---
title: "Net::Async::FastCGI::PSGI(3)"
name: "net-async-fastcgi-psgi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-async-fastcgi-psgi/"
description: "\"Net::Async::FastCGI::PSGI\" – use \"PSGI\" applications with \"Net::Async::FastCGI\""
---

<p>&quot;Net::Async::FastCGI::PSGI&quot; – use &quot;PSGI&quot; applications with &quot;Net::Async::FastCGI&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Async::FastCGI::PSGI;
   use IO::Async::Loop;
   my $loop = IO::Async::Loop-&gt;new;
   my $fcgi = Net::Async::FastCGI::PSGI-&gt;new(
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
   $loop-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This subclass of Net::Async::FastCGI allows a FastCGI responder to use a PSGI application to respond to requests. It acts as a gateway between the FastCGI connection from the webserver, and the &quot;PSGI&quot; application. Aside from the use of &quot;PSGI&quot; instead of the &quot;on_request&quot; event, this class behaves similarly to &quot;Net::Async::FastCGI&quot;.</p> <h2>PARAMETERS</h2>
<p>The following named parameters may be passed to &quot;new&quot; or &quot;configure&quot;:</p>
<dl> 
<dt>app =&gt; CODE</dt> 
<dd>Reference to the actual &quot;PSGI&quot; application to use for responding to requests</dd>
</dl> <h2>PSGI ENVIRONMENT</h2>
<p>The following extra keys are supplied to the environment of the &quot;PSGI&quot; app:</p>
<dl> 
<dt>&quot;net.async.fastcgi&quot;</dt> 
<dd>The &quot;Net::Async::FastCGI::PSGI&quot; object serving the request</dd> 
<dt>&quot;net.async.fastcgi.req&quot;</dt> 
<dd>The Net::Async::FastCGI::Request object representing this particular request</dd> 
<dt>&quot;io.async.loop&quot;</dt> 
<dd>The IO::Async::Loop object that the &quot;Net::Async::FastCGI::PSGI&quot; object is a member of.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>PSGI - Perl Web Server Gateway Interface Specification</li> <li>Plack::Handler::Net::Async::FastCGI - FastCGI handler for Plack using Net::Async::FastCGI</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
