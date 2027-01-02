---
title: "SOAP::WSDL::XSD::Typelib::SimpleType(3)"
name: "soap-wsdl-xsd-typelib-simpletype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-xsd-typelib-simpletype/"
description: "SOAP::WSDL::XSD::Typelib::SimpleType – simpleType base class"
---

<p>SOAP::WSDL::XSD::Typelib::SimpleType – simpleType base class</p> <h2>DESCRIPTION</h2>
<p>This module implements a base class for designing simple type classes modelling XML Schema simpleType definitions.</p> <h2>SYNOPSIS</h2>
<pre><code>    # example simpleType derived by restriction
    # XSD would be:
    # &lt;simpleType name="MySimpleType"&gt;
    #    &lt;restriction base="xsd:string" /&gt;
    # &lt;/simpleType&gt;
    package MySimpleType;
    use Class::Std::Fast::Storable constructor =&gt; 'none';
    # restriction base implemented via inheritance
    use SOAP::WSDL::XSD::Typelib::Builtin;
    use SOAP::WSDL::XSD::Typelib::SimpleType;
    use base qw(
        # derive by restriction
        'SOAP::WSDL::XSD::Typelib::SimpleType::restriction',
        # restriction base
        'SOAP::WSDL::XSD::Typelib::Builtin::string'
    );
    # example simpleType derived by list.
    # XSD would be:
    # &lt;simpleType name="MySimpleListType"&gt;
    #    &lt;list itemTipe="xsd:string" /&gt;
    # &lt;/simpleType&gt;
    package MySimpleListType;
    use Class::Std::Fast::Storable constructor =&gt; 'none';
    # restriction base implemented via inheritance
    use SOAP::WSDL::XSD::Typelib::Builtin;
    use base ('SOAP::WSDL::XSD::Typelib::SimpleType',
        'SOAP::WSDL::XSD::Typelib::Builtin::list',        # derive by list
        'SOAP::WSDL::XSD::Typelib::Builtin::string'       # list itemType
    );</code></pre><h2>How to write your own simple type</h2>
<p>Writing a simple type class is easy - all you have to do is setting up the base classes correctly.</p>
<p>The following rules apply:</p>
<ul> <li>simpleType derived via list <p>simpleType classes derived via list must inherit from these classes in exactly this order:</p>  <pre> SOAP::WSDL::XSD::Typelib::SimpleType
 SOAP::WSDL::XSD::Typelib::Builtin::list         # derive by list
 The::List::ItemType::Class                      # list itemType
    </pre> <p>The::List::ItemType::Class can either be a builtin class (see SOAP::WSDL::XSD::Builtin) or another simpleType class (any other class implementing the right methods is supported too, but not for the faint of heart).</p> </li> <li>simpleType derived via restriction <p>simpleType classes derived via restriction must inherit from these classes in exactly this order:</p>  <pre> SOAP::WSDL::XSD::Typelib::SimpleType               # you may leave this out
 SOAP::WSDL::XSD::Typelib::SimpleType::restriction  # derive by restriction
 The::Restriction::Base::Class                      # restriction base
    </pre> <p>The::Restriction::Base::Class can either be a builtin class (see SOAP::WSDL::XSD::Builtin) or another simpleType class.</p> <p>The slight inconsistency between the these variants is caused by the restriction element, which has different meanings for simpleType and complexType definitions.</p> </li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>Thread safety <p>SOAP::WSDL::XSD::Typelib::SimpleType uses Class::Std::Fast::Storable which uses Class::Std. Class::Std is not thread safe, so SOAP::WSDL::XSD::Typelib::SimpleType is neither.</p> </li> <li>union <p>union simple types are not supported yet.</p> </li> <li>XML Schema facets <p>No facets are implemented yet.</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: SimpleType.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/XSD/Typelib/SimpleType.pm $
</pre>
