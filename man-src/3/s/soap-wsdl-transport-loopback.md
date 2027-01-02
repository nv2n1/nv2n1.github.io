---
title: "SOAP::WSDL::Transport::Loopback(3)"
name: "soap-wsdl-transport-loopback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-transport-loopback/"
description: "SOAP::WSDL::Transport::Test – Loopback transport class for SOAP::WSDL"
---

<p>SOAP::WSDL::Transport::Test – Loopback transport class for SOAP::WSDL</p> <h2>SYNOPSIS</h2>
<pre><code> use SOAP::WSDL::Client;
 use SOAP::WSDL::Transport::Loopback;
 my $soap = SOAP::WSDL::Client-&gt;new()
 $soap-&gt;get_transport-&gt;set_base_dir('.');
 $soap-&gt;call('method', \%body, \%header);</code></pre><h2>DESCRIPTION</h2>
<p>SOAP::WSDL::Transport::Loopback is a loopback test transport backend for SOAP::WSDL.</p>
<p>When SOAP::WSDL::Transport::Loopback is used as transport backend, the request is returned as response. No data ever goes over the wire. This is particularly useful for testing SOAP::WSDL plugins and applications.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007 Martin Kutter. All rights reserved.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 218 $
 $LastChangedBy: kutterma $
 $Id: HTTP.pm 218 2007-09-10 16:19:23Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Transport/HTTP.pm $
</pre>
