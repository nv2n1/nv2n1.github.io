---
title: "SOAP::WSDL::Manual::Glossary(3)"
name: "soap-wsdl-manual-glossary"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-manual-glossary/"
description: "SOAP::WSDL::Manual::Glossary – Those acronyms and stuff"
---

<p>SOAP::WSDL::Manual::Glossary – Those acronyms and stuff</p> <h2>Glossary</h2> <h3>web service</h3>
<p>Web services are RPC (Remote Procedure Call) interfaces accessible via some internet protocol, typically via HTTP(S).</p> <h3>SOAP</h3>
<p>SOAP is (was - since 1.2 the name &quot;SOAP&quot; has no meaning any more) an acronym for Simple Object Access Protocol. SOAP is a W3C recommendation. The latest version of the SOAP specification may be found at &lt;http://www.w3.org/TR/soap/&gt;.</p>
<p>SOAP defines a protocol for message exchange between applications. The most popular usage is to use SOAP for remote procedure calls (RPC).</p>
<p>While one of the constituting aspects of a web service is its reachability via some internet protocol, you might as well define SOAP services accessible via postcards.</p>
<p>Despite it's former name, SOAP has nothing more to do with objects than cars have with pets - SOAP messages may, but not necessarily do carry objects, very much like your car may, but does not need to carry your pet.</p> <h3>WSDL</h3>
<p>WSDL is an acronym for Web Services Description Language. WSDL is a W3C recommendation. The latest version of the WSDL specification may be found at &lt;http://www.w3.org/TR/wsdl20/&gt;.</p>
<p>WSDL defines a XML-based language for describing web service interfaces, including SOAP interfaces.</p> <h3>WS-I</h3>
<p>WS-I (Web Services Interoperability Organization) is an open industry organisation chartered to promote Web service interoperability across platforms, operating systems, and programming languages.</p>
<p>WS-I publishes profiles, which provide implementation guidelines for how related Web services specifications should be used together for best interoperability. To date, WS-I has finalized the Basic Profile, Attachments Profile and Simple SOAP Binding Profile.</p>
<p>SOAP::WSDL aims at complying to the WS-I Basic Profile (but does not implement full support yet).</p> <h3>SOAP message styles</h3>
<p><i>rpc</i></p>
<p>Meant for transporting a RPC message. All contents of the SOAP body are put into a top-level node named equal to the SOAP operation.</p>
<p>WS-I Basic Profile allows the use of rpc message style.</p>
<p>SOAP::WSDL does not support rpc message style yet.</p>
<p>SOAP::Lite supports rpc message style only.</p>
<p><i>document</i></p>
<p>Meant for transporting arbitrary content. No additional nodes are inserted between the SOAP body and the actual content.</p>
<p>WS-I Basic Profile allows the use of document message style.</p> <h3>SOAP encoding styles</h3>
<p><i>encoded</i></p>
<p><i>literal</i></p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself.</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 391 $
 $LastChangedBy: kutterma $
 $Id: Glossary.pod 391 2007-11-17 21:56:13Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Manual/Glossary.pod $
</pre>
