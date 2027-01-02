---
title: "SOAP::WSDL::Generator::Template::XSD(3)"
name: "soap-wsdl-generator-template-xsd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-generator-template-xsd/"
description: "SOAP::WSDL::Generator::Template::XSD – XSD code generator"
---

<p>SOAP::WSDL::Generator::Template::XSD – XSD code generator</p> <h2>DESCRIPTION</h2>
<p>SOAP::WSDL's XSD code generator</p> <h2>SYNOPSIS</h2>
<pre><code>See wsdl2perl for an example on how to use this class.</code></pre><h2>METHODS</h2> <h3>new</h3>
<p>Constructor.</p>
<p>Options (Options can also be set via set_OPTION methods):</p>
<dl> 
<dt>•</dt> 
<dd>silent <p>Suppress warnings about what's being generated</p> </dd>
</dl> <h3>generate</h3>
<p>Shortcut for calling generate_typelib and generate_client</p> <h3>generate_client</h3>
<p>Generates a client interface</p> <h3>generate_server</h3>
<p>Generates a server class</p> <h3>generate_typelib</h3>
<p>Generates type and element classes</p> <h3>generate_typemap</h3>
<p>Generate a typemap class required by SOAP::WSDL's MessageParser</p> <h3>generate_interface</h3>
<p>(Deprecated) alias for generate_client</p> <h3>get_name_resolver</h3>
<p>Returns a name resolver template plugin</p> <h3>visit_XSD_Attribute</h3>
<p>Visitor method for SOAP::WSDL::XSD::Attribute. Should be factored out into visitor class.</p> <h3>visit_XSD_ComplexType</h3>
<p>Visitor method for SOAP::WSDL::XSD::ComplexType. Should be factored out into visitor class.</p> <h3>visit_XSD_Element</h3>
<p>Visitor method for SOAP::WSDL::XSD::Element. Should be factored out into visitor class.</p> <h3>visit_XSD_SimpleType</h3>
<p>Visitor method for SOAP::WSDL::XSD::SimpleType. Should be factored out into visitor class.</p> <h2>AUTHOR</h2>
<p>Replace the whitespace by @ for E-Mail Address.</p>

<pre> Martin Kutter E&lt;lt&gt;martin.kutter fen-net.deE&lt;gt&gt;
</pre> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008, 2009 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>Repository information</h2>
<pre> $Id: WSDLParser.pm 770 2009-01-24 22:55:54Z kutterma $
 $LastChangedDate: 2009-01-24 23:55:54 +0100 (Sa, 24 Jan 2009) $
 $LastChangedRevision: 770 $
 $LastChangedBy: kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Expat/WSDLParser.pm $
</pre>
