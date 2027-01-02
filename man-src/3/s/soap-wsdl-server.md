---
title: "SOAP::WSDL::Server(3)"
name: "soap-wsdl-server"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-server/"
description: "SOAP::WSDL::Server – WSDL based SOAP server base class"
---

<p>SOAP::WSDL::Server – WSDL based SOAP server base class</p> <h2>SYNOPSIS</h2>
<pre><code>Don't use directly, use the SOAP::WSDL::Server::* subclasses instead.</code></pre><h2>DESCRIPTION</h2>
<p>SOAP::WSDL::Server basically follows the architecture sketched below (though dispatcher classes are not implemented yet)</p>

<pre> SOAP Request           SOAP Response
       |                     ^
       V                     |
  ------------------------------------------
 |       SOAP::WSDL::Server                 |
 |  --------------------------------------  |
 | | Transport Class                      | |
 | |--------------------------------------| |
 | | Deserializer       | Serializer      | |
 | |--------------------------------------| |
 | | Dispatcher                           | |
 |  --------------------------------------  |
  ------------------------------------------
      | calls                 ^
      v                       | returns
   -------------------------------------
  |   Handler                           |
   -------------------------------------
</pre>
<p>All of the components (Transport class, deserializer, dispatcher and serializer) are implemented as plugins.</p>
<p>The architecture is not implemented as planned yet, but the dispatcher is currently part of SOAP::WSDL::Server, which aggregates serializer and deserializer, and is subclassed by transport classes (of which SOAP::WSDL::Server::CGI is the only implemented one yet).</p>
<p>The dispatcher is currently based on the SOAPAction header. This does not comply to the WS-I basic profile, which declares the SOAPAction as optional.</p>
<p>The final dispatcher will be based on wire signatures (i.e. the classes of the deserialized messages).</p>
<p>A hash-based dispatcher could be implemented by examining the top level hash keys.</p> <h2>EXCEPTION HANDLING</h2> <h3>Builtin exceptions</h3>
<p>SOAP::WSDL::Server handles the following errors itself:</p>
<p>In case of errors, a SOAP Fault containing an appropriate error message is returned.</p>
<ul> <li>XML parsing errors</li> <li>Configuration errors</li>
</ul> <h3>Throwing exceptions</h3>
<p>The proper way to throw a exception is just to die - SOAP::WSDL::Server::CGI catches the exception and sends a SOAP Fault back to the client.</p>
<p>If you want more control over the SOAP Fault sent to the client, you can die with a SOAP::WSDL::SOAP::Fault11 object - or just let the SOAP::Server's deserializer create one for you:</p>

<pre> my $soap = MyServer::SomeService-&gt;new();
 die $soap-&gt;get_deserializer()-&gt;generate_fault({
    code =&gt; 'SOAP-ENV:Server',
    role =&gt; 'urn:localhost',
    message =&gt; &quot;The error message to pas back&quot;,
    detail =&gt; &quot;Some details on the error&quot;,
 });
</pre>
<p>You may use any other object as exception, provided it has a <b>serialize()</b> method which returns the object's XML representation.</p> <h3>Subclassing</h3>
<p>To write a transport-specific SOAP Server, you should subclass SOAP::WSDL::Server.</p>
<p>See the &quot;SOAP::WSDL::Server::*&quot; modules for examples.</p>
<p>A SOAP Server must call the following method to actually handle the request:</p>
<p><i>handle</i></p>
<p>Handles the SOAP request.</p>
<p>Returns the response message as XML.</p>
<p>Expects a &quot;HTTP::Request&quot; object as only parameter.</p>
<p>You may use any other object as parameter, as long as it implements the following methods:</p>
<ul> <li>header <p>Called as header('SOAPAction'). Must return the corresponding HTTP header.</p> </li> <li>content <p>Returns the request message</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 391 $
 $LastChangedBy: kutterma $
 $Id: Client.pm 391 2007-11-17 21:56:13Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Client.pm $
</pre>
