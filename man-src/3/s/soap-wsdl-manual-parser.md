---
title: "SOAP::WSDL::Manual::Parser(3)"
name: "soap-wsdl-manual-parser"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-manual-parser/"
description: "SOAP::WSDL::Manual::Parser – How SOAP::WSDL parses XML messages"
---

<p>SOAP::WSDL::Manual::Parser – How SOAP::WSDL parses XML messages</p> <h2>Which XML message does SOAP::WSDL parse ?</h2>
<p>Naturally, there are two kinds of XML documents (or messages) SOAP::WSDL has to parse:</p>
<ul> <li>WSDL definitions</li> <li>SOAP messages</li>
</ul>
<p>There are different parser implementations available for SOAP messages and WSDL definitions.</p> <h2>WSDL definitions parser</h2> <h3>SOAP::WSDL::Expat::WSDLParser</h3>
<p>A parser for WSDL definitions based on XML::Parser::Expat.</p>

<pre> my $parser = SOAP::WSDL::Expat::WSDLParser-&gt;new();
 my $wsdl = $parser-&gt;parse_file( $filename );
</pre>
<p>The WSDL parser creates a tree of perl objects, whose root is a SOAP::WSDL::Definitions element.</p> <h2>SOAP messages parser</h2> <h3>SOAP::WSDL::Expat::MessageParser</h3>
<p>SOAP::WSDL::Expat::MessageParser converts SOAP messages to SOAP::WSDL::XSD object trees.</p>
<p>It uses a class resolvers for finding out which class a particular XML element should be of, and type libs containing these classes.</p>
<p><i>Creating a class resolver</i></p>
<p>The easiest way for creating a class resolver is to run SOAP::WSDL's generator.</p>
<p>See wsdl2perl.</p>
<p>The class resolver must implement a class method &quot;get_class&quot;, which is passed a list ref of the current element's XPath (relative to Body), split by /.</p>
<p>This method must return a class name appropriate for a XML element.</p>
<p>A class resolver package might look like this:</p>

<pre> package ClassResolver;
 my %class_list = (
    'EnqueueMessage' =&gt; 'Typelib::TEnqueueMessage',
    'EnqueueMessage/MMessage' =&gt; 'Typelib::TMessage',
    'EnqueueMessage/MMessage/MRecipientURI' =&gt; 'SOAP::WSDL::XSD::Builtin::anyURI',
    'EnqueueMessage/MMessage/MMessageContent' =&gt; 'SOAP::WSDL::XSD::Builtin::string',
 );
 sub new { return bless {}, 'ClassResolver' };
 sub get_class {
    my $name = join('/', @{ $_[1] });
    return ($class_list{ $name }) ? $class_list{ $name }
        : warn &quot;no class found for $name&quot;;
 };
 1;
</pre>
<p><i>Skipping unwanted items</i></p>
<p>Sometimes there's unnecessary information transported in SOAP messages.</p>
<p>To skip XML nodes (including all child nodes), just edit the type map for the message and set the type map entry to '__SKIP__'.</p>
<p>In the example above, EnqueueMessage/StuffIDontNeed and all child elements are skipped.</p>

<pre> my %class_list = (
    'EnqueueMessage' =&gt; 'Typelib::TEnqueueMessage',
    'EnqueueMessage/MMessage' =&gt; 'Typelib::TMessage',
    'EnqueueMessage/MMessage/MRecipientURI' =&gt; 'SOAP::WSDL::XSD::Builtin::anyURI',
    'EnqueueMessage/MMessage/MMessageContent' =&gt; 'SOAP::WSDL::XSD::Builtin::string',
    'EnqueueMessage/StuffIDontNeed' =&gt; '__SKIP__',
    'EnqueueMessage/StuffIDontNeed/Foo' =&gt; 'SOAP::WSDL::XSD::Builtin::string',
    'EnqueueMessage/StuffIDontNeed/Bar' =&gt; 'SOAP::WSDL::XSD::Builtin::string',
 );
</pre>
<p>Note that only SOAP::WSDL::Expat::MessageParser implements skipping elements at the time of writing.</p>
<p><i>Creating type lib classes</i></p>
<p>Every element must have a correspondent one in the type library.</p>
<p>Builtin types should be resolved as SOAP::WSDL::XSD::Builtin::* classes</p>
<p>Creating a type lib is easy: Just run SOAP::WSDL's generator - it will create both a typemap and the type lib classes for a WSDL file.</p>
<p>Sometimes it is nessecary to create type lib classes by hand - not all WSDL definitions are complete.</p>
<p>For writing your own lib classes, see SOAP::WSDL::XSD::Typelib::Element, SOAP::WSDL::XSD::Typelib::ComplexType and SOAP::WSDL::XSD::Typelib::SimpleType.</p> <h3>SOAP::WSDL::Expat::Message2Hash</h3>
<p>Transforms a SOAP message into a perl hash refs. Using this parser is usually triggered by calling the &quot;outputhash&quot; method of SOAP::WSDL, or by using SOAP::WSDL::Deserializer::Hash.</p>
<p>Acts somewhat like XML::Simple, but faster.</p>
<p>The following restrictions apply:</p>
<ul> <li>Ignores all namespaces</li> <li>Ignores all attributes</li> <li>Does not handle mixed content</li> <li>The SOAP header is ignored</li>
</ul> <h2>OLD SAX HANDLER</h2>
<p>Historically, SOAP::WSDL used SAX for parsing XML. The SAX handlers were implemented as XML::LibXML handlers, which also worked with XML::SAX::ParserFactory.</p>
<p>Support for SAX and XML::LibXML in SOAP::WSDL is discontinued for the following reasons:</p>
<ul> <li>Speed <p>XML::Parser::Expat is faster than XML::LibXML - at least when optimized for speed.</p> <p>High parsing speed is one of the key requirements for a SOAP toolkit - if XML serializing and (more important) deserializing are not fast enough, the whole toolkit is unusable.</p> </li> <li>Availability <p>XML::Parser is more popular than XML::LibXML.</p> </li> <li>Stability <p>XML::LibXML is based on the libxml2 library. Several versions of libxml2 are known to have specific bugs. As a workaround, there are often several versions of libxml2 installed on one system. This may lead to problems on operating systems which cannot load more than one version of a shared library simultaneously.</p> <p>XML::LibXML is also still under development, while XML::Parser has had time to stabilize.</p> </li> <li>SOAP::Lite uses XML::Parser <p>SOAP::Lite uses XML::Parser if available. SOAP::WSDL should not require users to install both XML::Parser and XML::LibXML.</p> </li>
</ul>
<p>The old SAX handler historically used in SOAP::WSDL are not included in the SOAP::WSDL package any more.</p>
<p>However, they may be obtained from the &quot;attic&quot; directory in SOAP::WSDL's SVN repository at</p>
<p>https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/attic</p>
<ul> <li>SOAP::WSDL::SAX::WSDLHandler <p>This is a SAX handler for parsing WSDL files into object trees SOAP::WSDL works with.</p> <p>It's built as a native handler for XML::LibXML, but will also work with XML::SAX::ParserFactory.</p> <p>To parse a WSDL file, use one of the following variants:</p>  <pre> my $parser = XML::LibXML-&gt;new();
 my $handler = SOAP::WSDL::SAX::WSDLHandler-&gt;new();
 $parser-&gt;set_handler( $handler );
 $parser-&gt;parse( $xml );
 my $data = $handler-&gt;get_data();
 
 my $handler = SOAP::WSDL::SAX::WSDLHandler-&gt;new({
        base =&gt; 'XML::SAX::Base'
 });
 my $parser = XML::SAX::ParserFactor-&gt;parser(
    Handler =&gt; $handler
 );
 $parser-&gt;parse( $xml );
 my $data = $handler-&gt;get_data();
    </pre> </li> <li>SOAP::WSDL::SAX::MessageHandler <p>This is a SAX handler for parsing WSDL files into object trees SOAP::WSDL works with.</p> <p>It's built as a native handler for XML::LibXML, but will also work with XML::SAX::ParserFactory.</p> <p>Can be used for parsing both streams (chunks) and documents.</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself.</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 391 $
 $LastChangedBy: kutterma $
 $Id: Parser.pod 391 2007-11-17 21:56:13Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Manual/Parser.pod $
</pre>
