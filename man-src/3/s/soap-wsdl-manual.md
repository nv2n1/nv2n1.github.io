---
title: "SOAP::WSDL::Manual(3)"
name: "soap-wsdl-manual"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-manual/"
description: "SOAP::WSDL::Manual – Accessing WSDL based web services"
---

<p>SOAP::WSDL::Manual – Accessing WSDL based web services</p> <h2>Accessing a WSDL-based web service</h2> <h3>Quick walk-through for the unpatient</h3>
<ul> <li>Create WSDL bindings  <pre>  perl wsdl2perl -b base_dir URL
    </pre> </li> <li>Look what has been generated <p>Check the results of the generator. There should be one MyInterfaces/SERVICE_NAME/PORT_NAME.pm file per port (and one directory per service).</p> </li> <li>Write script  <pre> use MyInterfaces::SERVICE_NAME::PORT_NAME;
 my $service = MyInterfaces::SERVICE_NAME::PORT_NAME-&gt;new();
 my $result = $service-&gt;SERVICE_METHOD();
 die $result if not $result;
 print $result;
    </pre> <p>&quot;perldoc MyInterfaces::SERVICE_NAME::PORT_NAME&quot; should give you some overview about the service's interface structure.</p> <p>The results of all calls to your service object's methods (except new) are objects based on SOAP::WSDL's XML schema implementation.</p> <p>To access the object's properties use get_NAME / set_NAME getter/setter methods with NAME corresponding to the XML tag name / the hash structure as showed in the generated pod.</p> </li> <li>Run script</li>
</ul> <h3>Instrumenting web services with interface classes</h3>
<p>SOAP::WSDL (starting from 2.00) instruments WSDL based web services with interface classes. This means that SOAP::WSDL features a code generator which creates one class for every web service you want to access.</p>
<p>Moreover, the data types from the WSDL definitions are also wrapped into classes and returned to the user as objects.</p>
<p>To find out which class a particular XML node should be, SOAP::WSDL uses typemaps. For every Web service, there's also a typemap created.</p> <h3>Interface class creation</h3>
<p>To create interface classes, follow the steps above.</p>
<p>If this works fine for you, skip the next paragraphs. If not, read on.</p>
<p>The steps to instrument a web service with SOAP::WSDL perl bindings (in detail) are as follows:</p>
<ul> <li>Gather web service information <p>You'll need to know at least a URL pointing to the web service's WSDL definition.</p> <p>If you already know more - like which methods the service provides, or how the XML messages look like, that's fine. All these things will help you later.</p> </li> <li>Create WSDL bindings  <pre> perl wsdl2perl -b base_dir URL
    </pre> <p>This will generate the perl bindings in the directory specified by base_dir.</p> <p>For more options, see wsdl2perl - you may want to specify class prefixes for XML type and element classes, type maps and interface classes, and you may even want to add custom typemap elements.</p> </li> <li>Check the result <p>There should be a bunch of classes for types (in the MyTypes:: namespace by default), elements (in MyElements::), and at least one typemap (in MyTypemaps::) and one or more interface classes (in MyInterfaces::).</p> <p>If you don't already know the details of the web service you're going to instrument, it's now time to read the perldoc of the generated interface classes. It will tell you what methods each service provides, and which parameters they take.</p> <p>If the WSDL definition is informative about what these methods do, the included perldoc will be, too - if not, blame the web service author.</p> </li> <li>Write a perl script (or module) accessing the web service.  <pre> use MyInterfaces::SERVICE_NAME::PORT_NAME;
 my $service = MyInterfaces::SERVICE_NAME::PORT_NAME-&gt;new();
 my $result = $service-&gt;SERVICE_METHOD();
 die $result if not $result;
 print $result;
    </pre> <p>The above handling of errors (&quot;die $result if not $result&quot;) may look a bit strange - it is due to the nature of the SOAP::WSDL::SOAP::Typelib::Fault11 objects SOAP::WSDL uses for signalling failure.</p> <p>These objects are false in boolean context, but serialize to their XML structure on stringification.</p> <p>You may, of course, access individual fault properties, too. To get a list of fault properties, see SOAP::WSDL::SOAP::Typelib::Fault11</p> </li>
</ul> <h3>Adding missing information</h3>
<p>Sometimes, WSDL definitions are incomplete. In most of these cases, proper fault definitions are missing. This means that though the specification says nothing about it, Fault messages include extra elements in the &lt;detail&gt; section, or errors are even indicated by non-fault messages.</p>
<p>There are two steps you need to perform for adding additional information.</p>
<ul> <li>Provide required type classes <p>For each extra data type used in the XML messages, a type class has to be created.</p> <p>It is strongly discouraged to use the same namespace for hand-written and generated classes - while generated classes may be many, you probably will only implement a few by hand. These (precious) few classes may get lost in the mass of (cheap) generated ones. Just imagine one of your co-workers (or even yourself) deleting the whole bunch and re-generating everything - oops - almost everything. You get the point.</p> <p>For simplicity, you probably just want to use builtin types wherever possible - you are probably not interested in whether a fault detail's error code is presented to you as a simpleType ranging from 1 to 10 (which you have to write) or as an int (which is a builtin type ready to use).</p> <p>Using builtin types for simpleType definitions may greatly reduce the number of additional classes you need to implement.</p> <p>If the extra type classes you need include &lt;complexType &gt; or &lt;element /&gt; definitions, see SOAP::WSDL::SOAP::Typelib::ComplexType and SOAP::WSDL::SOAP::Typelib::Element on how to create ComplexType and Element type classes.</p> </li> <li>Provide a typemap snippet to wsdl2perl <p>SOAP::WSDL uses typemaps for finding out into which class' object a XML node should be transformed.</p> <p>Typemaps basically map the path of every XML element inside the Body tag to a perl class.</p> <p>Typemap snippets have to look like this (which is actually the default Fault typemap included in every generated one):</p>  <pre> (
 'Fault' =&gt; 'SOAP::WSDL::SOAP::Typelib::Fault11',
 'Fault/faultcode' =&gt; 'SOAP::WSDL::XSD::Typelib::Builtin::anyURI',
 'Fault/faultactor' =&gt; 'SOAP::WSDL::XSD::Typelib::Builtin::anyURI',
 'Fault/faultstring' =&gt; 'SOAP::WSDL::XSD::Typelib::Builtin::string',
 'Fault/detail' =&gt; 'SOAP::WSDL::XSD::Typelib::Builtin::anyType',
 );
    </pre> <p>The lines are hash key - value pairs. The keys are the XPath expressions without occurrence numbers (like [1]) relative to the Body element. Namespaces are ignored.</p> <p>If you don't know about XPath: They are just the names of the XML tags, starting from the one inside &lt;Body&gt; up to the current one joined by /.</p> <p>One line for every XML node is required.</p> <p>You may use all builtin, generated or custom type class names as values.</p> <p>Use wsdl2perl -mi=FILE to include custom typemap snippets.</p> <p>Note that typemap include files for wsdl2perl must evaluate to a valid perl hash - it will be imported via eval (OK, to be honest: via <i>do </i><i>$file</i><i></i>, but that's almost the same...).</p> <p>Your extra statements are included last, so they override potential typemap statements with the same keys.</p> </li>
</ul> <h2>Accessing a web service without a WSDL definition</h2>
<p>Accessing a web service without a WSDL definition is more cumbersome. There are two ways to go:</p>
<ul> <li>Write a WSDL definition and generate interface <p>This is the way to go if you already are experienced in writing WSDL files. If you are not, be warned: Writing a correct WSDL is not an easy task, and writing correct WSDL files with only a text editor is almost impossible. You should definitely use a WSDL editor. The WSDL editor should support conformance checks for the WS-I Basic Profile (1.0 is preferred by SOAP::WSDL)</p> </li> <li>Write a typemap and class library from scratch <p>If the web service is relatively simple, this is probably easier than first writing a WSDL definition. Besides, it can be done in perl, a language you are probably more familiar with than WSDL.</p> <p>SOAP::WSDL::XSD::Typelib::ComplexType, SOAP::WSDL::XSD::Typelib::SimpleType and SOAP::WSDL::XSD::Typelib::Element tell you how to create subclasses of XML schema types.</p> <p>SOAP::WSDL::Manual::Parser will tell you how to create a typemap class.</p> </li>
</ul> <h2>Creating a SOAP Server</h2>
<p>Creating a SOAP server works just like creating a client - just add the &quot;--server&quot; or &quot;-s&quot; option to the call to &quot;wsdl2perl&quot;.</p>

<pre> perl wsdl2perl -s -b BASE_DIR URL
</pre>
<p>SOAP::WSDL currently includes classes for building a basic CGI and a mod_perl 2 based SOAP server.</p> <h2>SEE ALSO</h2>
<p>SOAP::WSDL::Manual::Cookbook cooking recipes for accessing web services, altering the XML Serializer and others.</p>
<p>SOAP::WSDL::Manual::XSD SOAP::WSDL's XML Schema implementation</p>
<p>SOAP::WSDL::Manual::Glossary The meaning of all these words</p>
<p>SOAP::WSDL::Client Basic client for SOAP::WSDL based interfaces</p>
<p>SOAP::WSDL an interpreting WSDL based SOAP client</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p>
