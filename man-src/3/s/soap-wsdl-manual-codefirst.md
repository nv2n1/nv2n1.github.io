---
title: "SOAP::WSDL::Manual::CodeFirst(3)"
name: "soap-wsdl-manual-codefirst"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-manual-codefirst/"
description: "CodeFirst – Writing Code-First Web Services with SOAP::WSDL"
---

<p>CodeFirst – Writing Code-First Web Services with SOAP::WSDL</p>
<p>Note: This document is just a collection of thought. There's no implementation yet.</p> <h3>How Data Class definitions could look like</h3>
<p><i>Moose</i></p>
<p>Of course SOAP::WSDL could (and probably should) just use Moose - it provides the full Metaclass Framework needed for generating Schemas from class definitions.</p>
<p>However, Moose is way too powerful for building (just) simple Data Transfer Objects which can be expressed in XML.</p>
<p>With Moose, a class could look like this:</p>

<pre> package MyElements::GenerateBarCode;
 use Moose;
 has 'xmlns' =&gt;
     is =&gt; 'ro',
     default =&gt; 'http://webservicex.net';
 has 'xmlname' =&gt;
     is =&gt; 'ro',
     default =&gt; 'GenerateBarCode';
 has 'BarCodeParam' =&gt;
      is =&gt; 'rw',
      type =&gt; 'MyTypes::BarCodeData';
 has 'BarCodeText' =&gt;
      is =&gt; 'rw',
      type =&gt; 'String';
 1;
</pre>
<p>This is - despite the condensed syntax - a lot of line noise.</p>
<p><i>Native SOAP::WSDL</i></p>
<p>SOAP::WSDL::XSD::Typelib::ComplexType (should) provide a simple setup method allowing a even shorter description (and offering the additional performance boost SOAP::WSDL has over Moose):</p>

<pre> package MyElements::GenerateBarCode;
 use strice; use warnings;
 use SOAP::WSDL::XSD::Typelib::Element;
 use SOAP::WSDL::XSD::Typelib::ComplexType;
 _namespace 'http://webservicex.net';    # might be better in the SOAP server interface
 _name 'GenerateBarCode';
 _elements
         BarCodeParam =&gt; 'MyTypes::BarCodeData',
         BarCodeText =&gt; 'string';
</pre>
<p>This would result in the following XML Schema (inside a schema with the namespace &quot;http://webservicex.net&quot; - the namespaces could even be declared outside the DTO classes.</p>

<pre> &lt;complexType name=&quot;GenerateBarCode&quot;&gt;
      &lt;sequence&gt;
           &lt;element name=&quot;BarCodeParam&quot; type=&quot;tns:BarCodeData&quot;/&gt;
           &lt;element name=&quot;BarCodeText&quot; type=&quot;xsd:string&quot;/&gt;
      &lt;/sequence&gt;
 &lt;/complexType&gt;
</pre> <h3>Interface definitions</h3>
<p>Perl does not have the concept of interfaces. However, Moose provides Roles, which can be used for defining interfaces.</p>
<p>However, it's not really necessary to define a interface Interface (in the sense of a Java interface) - a interface class is sufficient.</p>
<p>Subroutine attributes could be used for providing additional information - attributes in perl are much like annotations in Java</p>
<p>A interface could look like this:</p>

<pre> package MyServer::BarCode;
 use strict; use warnings;
 use SOAP::WSDL::Server::CodeFirst;
 sub generateBarCode :WebMethod(name=&lt;GenerateBarCode&gt;
     return=&lt;MyElements::GenerateBarcodeResponse&gt;
     body=&lt;MyElements::GenerateBarcode&gt;) {
     my ($self, $body, $header) = @_;
     my $result = MyElements::GenerateBarcodeResponse-&gt;new();
     return $result;
 };
 1;
</pre>
