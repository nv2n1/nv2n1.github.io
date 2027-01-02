---
title: "SOAP::WSDL::Generator::Iterator::WSDL11(3)"
name: "soap-wsdl-generator-iterator-wsdl11"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-generator-iterator-wsdl11/"
description: "SOAP::WSDL::Generator::Iterator::WSDL11 – WSDL 1.1 Iterator"
---

<p>SOAP::WSDL::Generator::Iterator::WSDL11 – WSDL 1.1 Iterator</p> <h2>SYNOPSIS</h2>
<pre><code> my $iter = SOAP::WSDL::Generator::Iterator::WSDL11-&gt;new({
     definitions =&gt; $wsdl
 });
 $iter-&gt;init();
 while (my $node = $iter-&gt;get_next()) {
     # do something with node - possibly call _accept with a visitor on it...
 }</code></pre><h2>DESCRIPTION</h2>
<p>Iterator for walking a WSDL 1.1 definition.</p>
<p>The iterator performs a depth-first search along the following path:</p>

<pre> service
 port
 binding
 operation
 input/output/fault of operation in portType
 message
 part
 type/element in XML schema
</pre>
<p>If you wonder about this path: This is how to look up which XML Schema element is associated with a operation from a service/port.</p> <h3>Example</h3>
<p>The nodes are returned in the order denoted in the following example:</p>

<pre> &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;
 &lt;!-- 1 --&gt;
 &lt;definitions xmlns:http=&quot;http://schemas.xmlsoap.org/wsdl/http/&quot;
   xmlns:soap=&quot;http://schemas.xmlsoap.org/wsdl/soap/&quot;
   xmlns:s=&quot;http://www.w3.org/2001/XMLSchema&quot; xmlns:s0=&quot;urn:HelloWorld&quot;
   targetNamespace=&quot;urn:HelloWorld&quot;
   xmlns=&quot;http://schemas.xmlsoap.org/wsdl/&quot;&gt;
   &lt;types&gt;
     &lt;s:schema elementFormDefault=&quot;qualified&quot; targetNamespace=&quot;urn:HelloWorld&quot;&gt;
       &lt;!-- 9 --&gt;
       &lt;s:element name=&quot;sayHello&quot;&gt;
         &lt;s:complexType&gt;
            &lt;s:sequence&gt;
              &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; name=&quot;name&quot; type=&quot;s:string&quot; /&gt;
              &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot; name=&quot;givenName&quot; type=&quot;s:string&quot; nillable=&quot;1&quot; /&gt;
            &lt;/s:sequence&gt;
            &lt;s:attribute name=&quot;testAttr&quot; type=&quot;s:string&quot; use=&quot;optional&quot;&gt;&lt;/s:attribute&gt;
          &lt;/s:complexType&gt;
        &lt;/s:element&gt;
        &lt;!-- 13 --&gt;
        &lt;s:element name=&quot;sayHelloResponse&quot;&gt;
          &lt;s:complexType&gt;
            &lt;s:sequence&gt;
              &lt;s:element minOccurs=&quot;0&quot; maxOccurs=&quot;1&quot;
                name=&quot;sayHelloResult&quot; type=&quot;s:string&quot; /&gt;
           &lt;/s:sequence&gt;
         &lt;/s:complexType&gt;
       &lt;/s:element&gt;
     &lt;/s:schema&gt;
   &lt;/types&gt;
   &lt;!-- 7 --&gt;
   &lt;message name=&quot;sayHelloSoapIn&quot;&gt;
     &lt;!-- 8 --&gt;
     &lt;part name=&quot;parameters&quot; element=&quot;s0:sayHello&quot; /&gt;
   &lt;/message&gt;
   &lt;!-- 11 --&gt;
   &lt;message name=&quot;sayHelloSoapOut&quot;&gt;
     &lt;!-- 12 --&gt;
     &lt;part name=&quot;parameters&quot; element=&quot;s0:sayHelloResponse&quot; /&gt;
   &lt;/message&gt;
   &lt;portType name=&quot;Service1Soap&quot;&gt;
     &lt;operation name=&quot;sayHello&quot;&gt;
     &lt;!-- 6 --&gt;
     &lt;input message=&quot;s0:sayHelloSoapIn&quot; /&gt;
     &lt;!-- 10 --&gt;
     &lt;output message=&quot;s0:sayHelloSoapOut&quot; /&gt;
   &lt;/operation&gt;
  &lt;/portType&gt;
    &lt;!-- 4 --&gt;
    &lt;binding name=&quot;Service1Soap&quot; type=&quot;s0:Service1Soap&quot;&gt;
        &lt;soap:binding transport=&quot;http://schemas.xmlsoap.org/soap/http&quot;
            style=&quot;document&quot; /&gt;
        &lt;!-- 5 --&gt;
        &lt;operation name=&quot;sayHello&quot;&gt;
            &lt;soap:operation soapAction=&quot;urn:HelloWorld#sayHello&quot;
                style=&quot;document&quot; /&gt;
            &lt;input&gt;
                &lt;soap:body use=&quot;literal&quot; /&gt;
            &lt;/input&gt;
            &lt;output&gt;
                &lt;soap:body use=&quot;literal&quot; /&gt;
            &lt;/output&gt;
        &lt;/operation&gt;
    &lt;/binding&gt;
    &lt;!-- 2 --&gt;
    &lt;service name=&quot;Service1&quot;&gt;
        &lt;!-- 3 --&gt;
        &lt;port name=&quot;Service1Soap&quot; binding=&quot;s0:Service1Soap&quot;&gt;
            &lt;soap:address
                location=&quot;http://localhost:81/soap-wsdl-test/helloworld.pl&quot; /&gt;
        &lt;/port&gt;
    &lt;/service&gt;
 &lt;/definitions&gt;
</pre>
<p>You should not rely too much on this order - it may change. Even though the current order will probably remain, the nodes currently skipped might be returned somewhere along the path.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 239 $
 $LastChangedBy: kutterma $
 $Id: Client.pm 239 2007-09-11 09:45:42Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Client.pm $
</pre>
