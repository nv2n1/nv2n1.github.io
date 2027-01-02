---
title: "SOAP::WSDL::Factory::Serializer(3)"
name: "soap-wsdl-factory-serializer"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-factory-serializer/"
description: "SOAP::WSDL::Factory::Serializer – Factory for retrieving serializer objects"
---

<p>SOAP::WSDL::Factory::Serializer – Factory for retrieving serializer objects</p> <h2>SYNOPSIS</h2>
<pre><code> # from SOAP::WSDL::Client:
 $serializer = SOAP::WSDL::Factory::Serializer-&gt;get_serializer({
     soap_version =&gt; $soap_version,
 });
 # in serializer class:
 package MyWickedSerializer;
 use SOAP::WSDL::Factory::Serializer;
 # register as serializer for SOAP1.2 messages
 SOAP::WSDL::Factory::Serializer-&gt;register( '1.2' , __PACKAGE__ );</code></pre><h2>DESCRIPTION</h2>
<p>SOAP::WSDL::Factory::Serializer serves as factory for retrieving serializer objects for SOAP::WSDL.</p>
<p>The actual work is done by specific serializer classes.</p>
<p>SOAP::WSDL::Serializer tries to load one of the following classes:</p>
<dl> 
<dt>•</dt> 
<dd>the class registered for the scheme via <b>register()</b></dd>
</dl> <h2>METHODS</h2> <h3>register</h3>
<pre> SOAP::WSDL::Serializer-&gt;register('1.1', 'MyWickedSerializer');
</pre>
<p>Globally registers a class for use as serializer class.</p> <h3>get_serializer</h3>
<p>Returns an object of the serializer class for this endpoint.</p> <h2>WRITING YOUR OWN SERIALIZER CLASS</h2> <h3>Registering a deserializer</h3>
<p>Serializer classes may register with SOAP::WSDL::Factory::Serializer.</p>
<p>Serializer objects may also be passed directly to SOAP::WSDL::Client by using the set_serializer method. Note that serializers objects set via SOAP::WSDL::Client's set_serializer method are discarded when the SOAP version is changed via set_soap_version.</p>
<p>Registering a serializer class with SOAP::WSDL::Factory::Serializer is done by executing the following code where $version is the SOAP version the class should be used for, and $class is the class name.</p>

<pre> SOAP::WSDL::Factory::Serializer-&gt;register( $version, $class);
</pre>
<p>To auto-register your transport class on loading, execute <b>register()</b> in your tranport class (see &quot;SYNOPSIS&quot; above).</p> <h3>Serializer package layout</h3>
<p>Serializer modules must be named equal to the serializer class they contain. There can only be one serializer class per serializer module.</p> <h3>Methods to implement</h3>
<p>Serializer classes must implement the following methods:</p>
<ul> <li>new <p>Constructor.</p> </li> <li>serialize <p>Serializes data to XML. The following named parameters are passed to the serialize method in a anonymous hash ref:</p>  <pre> {
   method =&gt; $operation_name,
   header =&gt; $header_data,
   body =&gt; $body_data,
 }
    </pre> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter. All rights reserved.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself.</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: Serializer.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Factory/Serializer.pm $
</pre>
