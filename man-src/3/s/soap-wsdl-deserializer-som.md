---
title: "SOAP::WSDL::Deserializer::SOM(3)"
name: "soap-wsdl-deserializer-som"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-deserializer-som/"
description: "SOAP::WSDL::Deserializer::SOM – Deserializer SOAP messages into SOM objects"
---

<p>SOAP::WSDL::Deserializer::SOM – Deserializer SOAP messages into SOM objects</p> <h2>SYNOPSIS</h2>
<pre><code> use SOAP::WSDL;
 use SOAP::WSDL::Deserializer::SOM;
 use SOAP::WSDL::Factory::Deserializer;
 SOAP::WSDL::Factory::Deserializer-&gt;register( '1.1', __PACKAGE__ );</code></pre><h2>DESCRIPTION</h2>
<p>Deserializer for creating SOAP::Lite's SOM object as result of a SOAP call.</p>
<p>This package is here for two reasons:</p>
<ul> <li>Compatibility <p>You don't have to change the rest of your SOAP::Lite based app when switching to SOAP::WSDL, but can just use SOAP::WSDL::Deserializer::SOM to get back the same objects as you were used to.</p> </li> <li>Completeness <p>SOAP::Lite covers much more of the SOAP specification than SOAP::WSDL.</p> <p>SOAP::WSDL::Deserializer::SOM can be used for content which cannot be deserialized by SOAP::WSDL::Deserializer::SOAP11. This may be XML including mixed content, attachements and other XML data not (yet) handled by SOAP::WSDL::Deserializer::SOAP11.</p> </li>
</ul>
<p>SOAP::WSDL::Deserializer::SOM is a subclass of SOAP::Deserializer from the SOAP::Lite package.</p> <h2>METHODS</h2> <h3>deserialize</h3>
<p>Deserializes a XML sting into a SOAP::SOM object. Returns a SOAP::Fault object on deserialization errors.</p> <h3>generate_fault</h3>
<p>Dies with a SOAP::Fault object.</p> <h2>USAGE</h2>
<p>SOAP::WSDL::Deserializer will not autoregister itself - to use it for a particular SOAP version just use the following lines:</p>

<pre> my $soap_version = '1.1'; # or '1.2', further versions may appear.
 use SOAP::WSDL::Deserializer::SOM;
 use SOAP::WSDL::Factory::Deserializer;
 SOAP::WSDL::Factory::Deserializer-&gt;register( $soap_version, __PACKAGE__ );
</pre> <h2>DIFFERENCES FROM OTHER CLASSES</h2> <h3>Differences from SOAP::Lite</h3>
<dl> 
<dt>•</dt> 
<dd>No on_fault handler <p>You cannot specify what to do when an error occurs - SOAP::WSDL will return a SOAP::Fault object on transport errors.</p> </dd>
</dl> <h3>Differences from other SOAP::WSDL::Deserializer classes</h3>
<dl> 
<dt>•</dt> 
<dd>generate_fault <p>SOAP::WSDL::Deserializer::SOM will die with a SOAP::Fault object on calls to generate_fault.</p> <p>This also means that a SOAP::Fault may be thrown as exception when using</p> </dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself.</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: SOM.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Deserializer/SOM.pm $
</pre>
