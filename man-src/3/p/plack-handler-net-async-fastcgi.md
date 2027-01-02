---
title: "Plack::Handler::Net::Async::FastCGI(3)"
name: "plack-handler-net-async-fastcgi"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-net-async-fastcgi/"
description: "\"Plack::Handler::Net::Async::FastCGI\" – FastCGI handler for Plack using Net::Async::FastCGI"
---

<p>&quot;Plack::Handler::Net::Async::FastCGI&quot; – FastCGI handler for Plack using Net::Async::FastCGI</p> <h2>DESCRIPTION</h2>
<p>This module allows Plack to run a PSGI application as a standalone FastCGI daemon under IO::Async, by using Net::Async::FastCGI.</p>

<pre>   plackup -s Net::Async::FastCGI --listen &quot;:2000&quot; application.psgi
</pre>
<p>This is internally implemented using Net::Async::FastCGI::PSGI; further information on environment etc.. is documented there.</p> <h2>SEE ALSO</h2>
<ul> <li>Net::Async::FastCGI - use FastCGI with IO::Async</li> <li>Plack - Perl Superglue for Web frameworks and Web Servers (PSGI toolkit)</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
