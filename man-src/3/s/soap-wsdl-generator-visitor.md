---
title: "SOAP::WSDL::Generator::Visitor(3)"
name: "soap-wsdl-generator-visitor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-generator-visitor/"
description: "SOAP::WSDL::Generator::Visitor – SOAP::WSDL's Visitor-based Code Generator"
---

<p>SOAP::WSDL::Generator::Visitor – SOAP::WSDL's Visitor-based Code Generator</p> <h2>DESCRIPTION</h2>
<p>SOAP::WSDL features a code generating facility. This code generation facility (in fact there are several of them) is implemented as Visitor to SOAP::WSDL::Base-derived objects.</p> <h3>The Visitor Pattern</h3>
<p>The Visitor design pattern is one of the object oriented design pattern described by [GHJV1995].</p>
<p>A Visitor is an object implementing some behaviour for a fixed set of classes, whose implementation would otherwise need to be scattered across those classes' implementations.</p>
<p>Visitors are usually combined with Iterators for traversing either a list or tree of objects.</p>
<p>A Visitor's methods are called using the so-called double dispatch technique. To allow double dispatching, the Visitor implements one method for every class to be handled, whereas every class implements just one method (commonly named &quot;access&quot;), which does nothing more than calling a method on the reference given, with the self object as parameter.</p>
<p>If all this sounds strange, maybe an example helps. Imagine you had a list of person objects and wanted to print out a list of their names (or address stamps or everything else you like). This can easily be implemented with a Visitor:</p>

<pre>    package PersonVisitor;
    use Class::Std;    # handles all basic stuff like constructors etc.
    sub visit_Person {
        my ( $self, $object ) = @_;
        print &quot;Person name is &quot;, $object-&gt;get_name(), &quot;\n&quot;;
    }
    package Person;
    use Class::Std;
    my %name : ATTR(:name&lt;name&gt; :default&lt;anonymous&gt;);
    sub accept { $_[1]-&gt;visit_Person( $_[0] ) }
    package main;
    my @person_from = ();
    for (qw(Gamma Helm Johnson Vlissides)) {
        push @person_from, Person-&gt;new( { name =&gt; $_ } );
    }
    my $visitor = PersonVisitor-&gt;new();
    for (@person_from) {
        $_-&gt;accept($visitor);
    }
    # will print
    Person name is Gamma
    Person name is Helm
    Person name is Johnson
    Person name is Vlissides
</pre>
<p>While using this pattern for just printing a list may look a bit over-sized, it may become handy if you need multiple output formats and different classes to operate on.</p>
<p>The main benefits using visitors are:</p>
<ul> <li>Grouping related behaviour in one class <p>Related behaviour for several classes can be grouped together in the Visitor class. The behaviour can easily be changed by changing the code in one class, instead of having to change all the visited classes.</p> </li> <li>Cleaning up the data classes' implementations <p>If classes holding data also implement several different output formats or other (otherwise unrelated) behaviour, they tend to get bloated.</p> </li> <li>Adding behaviour is easy <p>Swapping out the visitor class allows easy alterations of behaviour. So on a list of Persons, one Visitor may print address stamps, while another one prints out a phone number list.</p> </li>
</ul>
<p>Of course, there are also drawbacks in the visitor pattern:</p>
<ul> <li>Changes in the visited classes are expensive <p>If one of the visited classes changes (or is added), all visitors must be updated to reflect this change. This may be rather expensive if classes change often.</p> </li> <li>The visited classes must expose all data required <p>Visitors may need to use the internals of a class. This may result in fidelling with a object's internals, or a bloated interface in the visited class.</p> </li>
</ul>
<p>Visitors are usually accompanied by a Iterator. The Iterator may be implemented in the visited classes, in the Visitor, or somewhere else (in the example it was somewhere else).</p>
<p>The Iterator decides which object to visit next.</p> <h3>Why SOAP::WSDL uses the Visitor pattern for Code Generation</h3>
<p>Code generation in SOAP::WSDL means generating various artefacts:</p>
<ul> <li>Typemaps <p>For every WSDL definition, a Typemap is created. The Typemap is used later as an aid in parsing the SOAP XML messages.</p> </li> <li>Type Classes <p>For every type defined in the WSDL's schema, a Type Class is generated.</p> <p>These classes are instantiated later as a result of parsing SOAP XML messages.</p> </li> <li>Interface Classes <p>For every service, a interface class is generated. This class is later used by programmers accessing the service</p> </li> <li>Documentation <p>Both Type Classes and Interface Classes include documentation. Additional documentation may be generated as a hint for programmers, or later for mimicking .NET's .asmx example pages.</p> </li>
</ul>
<p>All these behaviours could well be (and have historically been) implemented in the classes holding the WSDL data. This made these classes rather bloated, and made it hard to change behaviour (like supporting SOAP Headers, supporting atomic types, and other features which were missing from early versions of SOAP::WSDL).</p>
<p>Implementing these behaviours in Visitor classes eases adding new behaviours, and reducing the incompletenesses still inherent in SOAP::WSDL's WSDL and XML schema implementation.</p> <h3>Implementation</h3>
<p><i>accept</i></p>
<p>SOAP::WSDL::Base defines an accept method which expects a Visitor as only parameter.</p>
<p>The method visit_Foo_Bar is called on the visitor, with the self object as parameter.</p>
<p>The actual method name is constructed this way:</p>
<ul> <li>SOAP::WSDL is stripped from the class name</li> <li>All remaining :: s are replaced by _</li>
</ul>
<p>Example:</p>
<p>When visiting a SOAP::WSDL::XSD::ComplexType object, the method visit_XSD_ComplexType is called on the visitor.</p> <h3>Writing your own visitor</h3>
<p>SOAP::WSDL eases writing your own visitor. This might be required if you need some special output format from a WSDL file or want to feed your own serializer/deserializer pair with custom configuration data. Or maybe you want to generate C# code from it...</p>
<p>To write your own code generating visitor, you should subclass SOAP::WSDL::Generator::Visitor. It implements (empty) default methods for all SOAP::WSDL data classes:</p>
<ul> <li>visit_Definitions</li> <li>visit_Binding</li> <li>visit_Message</li> <li>visit_Operation</li> <li>visit_OpMessage</li> <li>visit_Part</li> <li>visit_Port</li> <li>visit_PortType</li> <li>visit_Service</li> <li>visit_SoapOperation</li> <li>visit_Types</li> <li>visit_XSD_Schema</li> <li>visit_XSD_ComplexType</li> <li>visit_XSD_Element</li> <li>visit_XSD_SimpleType</li>
</ul>
<p>In your Visitor, you must implement visit_Foo methods for all classes you wish to visit.</p>
<p>The SOAP::WSDL::Generator::Visitor implementations include part of their own Iterator (which means they know how to find the next objects to visit). You may or may not choose to implement a separate Iterator.</p>
<p>Letting a visitor implementing its own Iterator visit a WSDL definition is as easy as writing something like this:</p>

<pre> my $visitor = MyVisitor-&gt;new();
 my $parser = SOAP::WSDL::Expat::WSDLParser-&gt;new();
 my $definitions = $parser-&gt;parse_file('my.wsdl'):
 $definitions-&gt;_accept( $visitor );
</pre>
<p>If you need an iterator following the somewhat crude path of dependencies in a WSDL1.1 definition, you might want to look at SOAP::WSDL::Generator::Iterator::WSDL11.</p> <h2>REFERENCES</h2>
<dl> 
<dt>•</dt> 
<dd>[GHJV1995] <p>Erich Gamma, Richard Helm, Ralph E. Johnson, John Vlissides, (1995): Design Patterns. Elements of Reusable Object-Oriented Software. Addison-Wesley Longman, Amsterdam.</p> </dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 391 $
 $LastChangedBy: kutterma $
 $Id: Client.pm 391 2007-11-17 21:56:13Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/Client.pm $
</pre>
