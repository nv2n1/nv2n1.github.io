---
title: "SOAP::WSDL::Transport::Test(3)"
name: "soap-wsdl-transport-test"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-transport-test/"
description: "SOAP::WSDL::Transport::Test – Test transport class for SOAP::WSDL"
---

<p>SOAP::WSDL::Transport::Test – Test transport class for SOAP::WSDL</p> <h2>SYNOPSIS</h2>
<pre><code> use SOAP::WSDL::Client;
 use SOAP::WSDL::Transport::Test;
 my $soap = SOAP::WSDL::Client-&gt;new()
 $soap-&gt;get_transport-&gt;set_base_dir('.');
 $soap-&gt;call('method', \%body, \%header);</code></pre><h2>DESCRIPTION</h2>
<p>SOAP::WSDL::Transport::Test is a file-based test transport backend for SOAP::WSDL.</p>
<p>When SOAP::WSDL::Transport::Test is used as transport backend, the response is read from a XML file and the request message is discarded. This is particularly useful for testing SOAP::WSDL plugins.</p> <h3>Filename resolution</h3>
<p>SOAP::WSDL::Transport makes up the response XML file name from the SOAPAction of the request. The following filename is used:</p>

<pre> base_dir / soap_action .xml
</pre>
<p>The protocol scheme (e.g. http:) and two heading slashes (//) are stripped from the soap_action.</p>
<p>base_dir defaults to '.'</p>
<p>Examples:</p>

<pre> SOAPAction: http://somewhere.over.the.rainbow/webservice/webservice.asmx
 Filename: ./somewhere.over.the.rainbow/webservice/webservice.asmx.xml
 SOAPAction: uri:MyWickedService/test
 Filename: ./MyWickedService/test.xml
</pre> <h2>METHODS</h2> <h3>set_base_dir</h3>
<p>Sets the base directory SOAP::WSDL::Transport::Test should look for response files.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007 Martin Kutter. All rights reserved.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 218 $
 $LastChangedBy: kutterma $
 $Id: HTTP.pm 218 2007-09-10 16:19:23Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Transport/HTTP.pm $
</pre>
