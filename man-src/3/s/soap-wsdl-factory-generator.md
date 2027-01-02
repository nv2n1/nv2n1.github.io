---
title: "SOAP::WSDL::Factory::Generator(3)"
name: "soap-wsdl-factory-generator"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-factory-generator/"
description: "SOAP::WSDL::Factory:Generator – Factory for retrieving generator objects"
---

<p>SOAP::WSDL::Factory:Generator – Factory for retrieving generator objects</p> <h2>SYNOPSIS</h2>
<pre><code> # from SOAP::WSDL::Client:
 $generator = SOAP::WSDL::Factory::Generator-&gt;get_generator({
     soap_version =&gt; $soap_version,
 });
 # in generator class:
 package MyWickedGenerator;
 use SOAP::WSDL::Factory::Generator;
 # register as generator for SOAP1.2 messages
 SOAP::WSDL::Factory::Generator-&gt;register( '1.2' , __PACKAGE__ );</code></pre><h2>DESCRIPTION</h2>
<p>SOAP::WSDL::Factory::Generator serves as factory for retrieving generator objects for SOAP::WSDL.</p>
<p>The actual work is done by specific generator classes.</p>
<p>SOAP::WSDL::Generator tries to load one of the following classes:</p>
<dl> 
<dt>•</dt> 
<dd>the class registered for the scheme via <b>register()</b></dd>
</dl> <h2>METHODS</h2> <h3>register</h3>
<pre> SOAP::WSDL::Generator-&gt;register('Lite', 'MyWickedGenerator');
</pre>
<p>Globally registers a class for use as generator class.</p> <h3>get_generator</h3>
<p>Returns an object of the generator class for this endpoint.</p> <h2>WRITING YOUR OWN GENERATOR CLASS</h2> <h3>Registering a generator</h3>
<p>Generator classes may register with SOAP::WSDL::Factory::Generator.</p>
<p>Registering a generator class with SOAP::WSDL::Factory::Generator is done by executing the following code where $version is the SOAP version the class should be used for, and $class is the class name.</p>

<pre> SOAP::WSDL::Factory::Generator-&gt;register( $version, $class);
</pre>
<p>To auto-register your transport class on loading, execute <b>register()</b> in your generator class (see SYNOPSIS above).</p> <h3>Generator package layout</h3>
<p>Generator modules must be named equal to the generator class they contain. There can only be one generator class per generator module.</p> <h3>Methods to implement</h3>
<p>Generator classes must implement the following methods:</p>
<ul> <li>new <p>Constructor.</p> </li> <li>generate <p>Generate SOAP interface</p> </li>
</ul>
<p>Generators may implements one or more of the following configuration methods. All of them are tried via <b>can()</b> by wsdl2perl.</p>
<ul> <li>set_wsdl <p>Set the raw WSDL XML. Implement if you have your own WSDL parser.</p> </li> <li>set_definitions <p>Sets the (parsed) SOAP::WSDL::Definitions object.</p> </li> <li>set_type_prefix <p>Sets the prefix for XML Schema type classes</p> </li> <li>set_element_prefix <p>Sets the prefix for XML Schema element classes</p> </li> <li>set_typemap_prefix <p>Sets the prefix for typemap classes (class resolvers).</p> </li> <li>set_interface_prefix <p>Sets the prefix for interface classes</p> </li> <li>set_typemap <p>Set user-defined typemap snippet</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter. All rights reserved.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 176 $
 $LastChangedBy: kutterma $
 $Id: Serializer.pm 176 2007-08-31 15:28:29Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Factory/Serializer.pm $
</pre>
