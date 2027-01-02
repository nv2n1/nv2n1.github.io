---
title: "Net::FastCGI(3)"
name: "net-fastcgi"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-fastcgi/"
description: "Net::FastCGI – FastCGI Toolkit"
---

<p>Net::FastCGI – FastCGI Toolkit</p> <h2>DESCRIPTION</h2>
<p>This distribution aims to provide a complete API for working with the FastCGI protocol.</p>
<p>The primary goal is to provide a function oriented and object oriented API which are not tied to a specific I/O model or framework.</p>
<p>Secondary goal is to provide higher level tools/API which can be used for debugging and interoperability testing.</p> <h2>PROGRESS</h2>
<p>The function oriented API is considered feature complete. Net::FastCGI::Protocol provides functions to build and parse all FastCGI v1.0 messages, also provided is a few convenient higher level functions such as &quot;build_begin_request()&quot;, &quot;build_end_request()&quot;, &quot;parse_record()&quot; and &quot;dump_record()&quot;.</p>
<p>Work has begun on object oriented implementation and a simple blocking I/O class which is intended for testing and debugging.</p> <h2>PACKAGES</h2>
<dl> 
<dt>Net::FastCGI::Constant</dt> 
<dd>FastCGI protocol constants.</dd> 
<dt>Net::FastCGI::IO</dt> 
<dd>Provides functions to read and write FastCGI messages.</dd> 
<dt>Net::FastCGI::Protocol</dt> 
<dd>Provides functions to build and parse FastCGI messages.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>Environment variable &quot;NET_FASTCGI_PP&quot; can be set to a true value before loading this package to disable usage of XS implementation.</p> <h2>PREREQUISITES</h2> <h3>Run-Time</h3>
<dl> 
<dt>perl 5.6 or greater.</dt> 
 
<dt>Carp, core module.</dt> 
 
<dt>Exporter, core module.</dt> 

</dl> <h3>Build-Time</h3>
<p>In addition to Run-Time:</p>
<dl> 
<dt>Test::More 0.47 or greater, core module since 5.6.2.</dt> 
 
<dt>Test::Exception.</dt> 
 
<dt>Test::HexString.</dt> 

</dl> <h2>SEE ALSO</h2> <h3>Community</h3>
<dl> 
<dt>Official FastCGI site</dt> 
<dd>&lt;http://www.fastcgi.com/&gt;</dd>
</dl> <h3>Standards</h3>
<dl> 
<dt>FastCGI Specification Version 1.0</dt> 
<dd>&lt;http://www.fastcgi.com/devkit/doc/fcgi-spec.html&gt;</dd> 
<dt>RFC 3875 - The Common Gateway Interface (CGI) Version 1.1</dt> 
<dd>&lt;http://tools.ietf.org/html/rfc3875&gt;</dd>
</dl> <h3>White papers</h3>
<dl> 
<dt>FastCGI: A High-Performance Web Server Interface</dt> 
<dd>&lt;http://www.fastcgi.com/devkit/doc/fastcgi-whitepaper/fastcgi.htm&gt;</dd> 
<dt>FastCGI - The Forgotten Treasure</dt> 
<dd>&lt;http://cryp.to/publications/fastcgi/&gt;</dd>
</dl> <h3>Perl implementations</h3>
<dl> 
<dt>AnyEvent::FCGI</dt> 
<dd>Application server implementation, built on top of AnyEvent. Supports Responder role. Capable of multiplexing.</dd> 
<dt>FCGI</dt> 
<dd>Application server implementation, built on top of &quot;libfcgi&quot; (reference implementation). Supports all FastCGI roles. Responds to management records. Processes requests synchronously.</dd> 
<dt>FCGI::Async</dt> 
<dd>Application server implementation, built on top of IO::Async. Supports Responder role. Responds to management records. Capable of multiplexing.</dd> 
<dt>FCGI::Client</dt> 
<dd>Client (Web server) implementation. Supports Responder role.</dd> 
<dt>FCGI::EV</dt> 
<dd>Application server implementation, built on top of EV. Supports Responder role.</dd> 
<dt>Mojo::Server::FastCGI</dt> 
<dd>Application server implementation. Supports Responder role. Processes requests synchronously.</dd> 
<dt>POE::Component::FastCGI</dt> 
<dd>Application server implementation, built on top of POE. Supports Responder role. Capable of multiplexing.</dd>
</dl> <h2>SUPPORT</h2>
<p>Please report any bugs or feature requests to &quot;bug-net-fastcgi@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Net-FastCGI&gt;</p> <h2>AUTHOR</h2>
<p>Christian Hansen &quot;chansen@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010 by Christian Hansen.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
