---
title: "SOAP::WSDL::Factory::Deserializer(3)"
name: "soap-wsdl-factory-deserializer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-factory-deserializer/"
description: "SOAP::WSDL::Factory::Deserializer – Factory for retrieving Deserializer objects"
---

<p>SOAP::WSDL::Factory::Deserializer – Factory for retrieving Deserializer objects</p> <h2>SYNOPSIS</h2>
<pre><code> # from SOAP::WSDL::Client:
 $deserializer = SOAP::WSDL::Factory::Deserializer-&gt;get_deserializer({
     soap_version =&gt; $soap_version,
     class_resolver =&gt; $class_resolver,
 });
 # in deserializer class:
 package MyWickedDeserializer;
 use SOAP::WSDL::Factory::Deserializer;
 # register class as deserializer for SOAP1.2 messages
 SOAP::WSDL::Factory::Deserializer-&gt;register( '1.2' , __PACKAGE__ );</code></pre><h2>DESCRIPTION</h2>
<p>SOAP::WSDL::Factory::Deserializer serves as factory for retrieving deserializer objects for SOAP::WSDL.</p>
<p>The actual work is done by specific deserializer classes.</p>
<p>SOAP::WSDL::Deserializer tries to load one of the following classes:</p>
<dl> 
<dt>•</dt> 
<dd>The class registered for the scheme via <b>register()</b></dd>
</dl>
<p>By default, SOAP::WSDL::Deserializer::XSD is registered for SOAP1.1 messages.</p> <h2>METHODS</h2> <h3>register</h3>
<pre> SOAP::WSDL::Deserializer-&gt;register('1.1', 'MyWickedDeserializer');
</pre>
<p>Globally registers a class for use as deserializer class.</p> <h3>get_deserializer</h3>
<p>Returns an object of the deserializer class for this endpoint.</p> <h2>WRITING YOUR OWN DESERIALIZER CLASS</h2>
<p>Deserializer classes may register with SOAP::WSDL::Factory::Deserializer.</p> <h3>Registering a deserializer</h3>
<p>Registering a deserializer class with SOAP::WSDL::Factory::Deserializer is done by executing the following code where $version is the SOAP version the class should be used for, and $class is the class name.</p>

<pre> SOAP::WSDL::Factory::Deserializer-&gt;register( $version, $class);
</pre>
<p>To auto-register your transport class on loading, execute <b>register()</b> in your tranport class (see SYNOPSIS above).</p> <h3>Deserializer package layout</h3>
<p>Deserializer modules must be named equal to the deserializer class they contain. There can only be one deserializer class per deserializer module.</p> <h3>Methods to implement</h3>
<p>Deserializer classes must implement the following methods:</p>
<ul> <li>new <p>Constructor.</p> </li> <li>deserialize <p>Deserialize data from XML to arbitrary formats.</p> <p><b>deserialize()</b> must return a fault indicating that deserializing failed if any error is encountered during the process of deserializing the XML message.</p> <p>The following positional parameters are passed to the deserialize method:</p>  <pre> $content   - the xml message
    </pre> </li> <li>generate_fault <p>Generate a fault in the supported format. The following named parameters are passed as a single hash ref:</p>  <pre> code       - The fault code, e.g. 'soap:Server' or the like
 role       - The fault role (actor in SOAP1.1)
 message    - The fault message (faultstring in SOAP1.1)
    </pre> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter. All rights reserved.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 176 $
 $LastChangedBy: kutterma $
 $Id: Serializer.pm 176 2007-08-31 15:28:29Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Factory/Serializer.pm $
</pre>
