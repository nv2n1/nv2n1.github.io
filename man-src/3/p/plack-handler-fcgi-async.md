---
title: "Plack::Handler::FCGI::Async(3)"
name: "plack-handler-fcgi-async"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-handler-fcgi-async/"
description: "\"Plack::Handler::FCGI::Async\" – FastCGI handler for Plack using FCGI::Async"
---

<p>&quot;Plack::Handler::FCGI::Async&quot; – FastCGI handler for Plack using FCGI::Async</p> <h2>DESCRIPTION</h2>
<p>This module allows Plack to run a PSGI application as a standalone FastCGI daemon under IO::Async, by using FCGI::Async.</p>

<pre> plackup -s FCGI::Async --listen &quot;:2000&quot; application.psgi
</pre>
<p>This is internally implemented using FCGI::Async::PSGI; further information on environment etc.. is documented there.</p> <h2>SEE ALSO</h2>
<ul> <li>FCGI::Async - use FastCGI with IO::Async</li> <li>Plack - Perl Superglue for Web frameworks and Web Servers (PSGI toolkit)</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
