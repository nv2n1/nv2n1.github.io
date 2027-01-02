---
title: "SOAP::WSDL::Server::Simple(3)"
name: "soap-wsdl-server-simple"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-server-simple/"
description: "SOAP::WSDL::Server::Simple – CGI based SOAP server for HTTP::Server::Simple"
---

<p>SOAP::WSDL::Server::Simple – CGI based SOAP server for HTTP::Server::Simple</p> <h2>SYNOPSIS</h2>
<pre><code> package TestServer;
 use base qw(HTTP::Server::Simple::CGI);
 use MyServer::TestService::TestPort;
 sub handle_request {
     my ($self, $cgi) = @_;
     my $server = MyServer::TestService::TestPort-&gt;new({
         dispatch_to =&gt; 'main',
         transport_class =&gt; 'SOAP::WSDL::Server::Simple',
     });
     $server-&gt;handle($cgi);
 }
 my $httpd = __PACKAGE__-&gt;new();
 $httpd-&gt;run();</code></pre><h2>USAGE</h2>
<p>To use SOAP::WSDL::Server::Simple efficiently, you should first create a server interface using wsdl2perl.</p>
<p>SOAP::WSDL::Server::Simple dispatches all calls to appropriately named methods in the class or object set via &quot;dispatch_to&quot;.</p>
<p>See the generated server class on details.</p> <h2>DESCRIPTION</h2>
<p>Lightweight SOAP server for use with HTTP::Server::Simple, mainly designed for testing purposes. It allows one to set up a simple SOAP server without having to configure CGI or mod_perl stuff.</p>
<p>SOAP::WSDL::Server::Simple is not recommended for production use.</p> <h2>METHODS</h2> <h3>handle</h3>
<p>See synopsis above.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 391 $
 $LastChangedBy: kutterma $
 $Id: Client.pm 391 2007-11-17 21:56:13Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Client.pm $
</pre>
