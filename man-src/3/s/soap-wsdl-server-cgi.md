---
title: "SOAP::WSDL::Server::CGI(3)"
name: "soap-wsdl-server-cgi"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-server-cgi/"
description: "SOAP::WSDL::Server::CGI – CGI based SOAP server"
---

<p>SOAP::WSDL::Server::CGI – CGI based SOAP server</p> <h2>SYNOPSIS</h2>
<pre><code> use MyServer::TestService::TestPort;
 my $server = MyServer::TestService::TestPort-&gt;new({
    dispatch_to =&gt; 'main',
    transport_class =&gt; 'SOAP::WSDL::Server::CGI',   # optional, default
 });
 $server-&gt;handle();</code></pre><h2>USAGE</h2>
<p>To use SOAP::WSDL::Server::CGI efficiently, you should first create a server interface using wsdl2perl.</p>
<p>SOAP::WSDL::Server dispatches all calls to appropriately named methods in the class or object set via &quot;dispatch_to&quot;.</p>
<p>See the generated server class on details.</p> <h2>DESCRIPTION</h2>
<p>Lightweight CGI based SOAP server. SOAP::WSDL::Server::CGI does not provide the fancier things of CGI handling, like URL parsing, parameter extraction or the like, but provides a basic SOAP server using SOAP::WSDL::Server.</p> <h2>METHODS</h2> <h3>handle</h3>
<p>See synopsis above.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 391 $
 $LastChangedBy: kutterma $
 $Id: Client.pm 391 2007-11-17 21:56:13Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Client.pm $
</pre>
