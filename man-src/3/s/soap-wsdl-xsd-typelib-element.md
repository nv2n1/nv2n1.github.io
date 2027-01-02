---
title: "SOAP::WSDL::XSD::Typelib::Element(3)"
name: "soap-wsdl-xsd-typelib-element"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-xsd-typelib-element/"
description: "SOAP::WSDL::XSD::Typelib::Element – element base clase"
---

<p>SOAP::WSDL::XSD::Typelib::Element – element base clase</p> <h2>SYNOPSIS</h2>
<p>This example creates a class for this XML schema definition:</p><pre><code> &lt;element name="MyElement" type="xsd:string" nillable="1"
   minOccurs="1" maxOccurs="1"/&gt;
 package MyElement;
 use strict;
 use Class::Std::Fast::Storable constructor =&gt; 'none';
 use base (
    'SOAP::WSDL::XSD::Typelib::Element',
    'SOAP::WSDL::XSD::Typelib::Builtin::string',
 );
 __PACKAGE__-&gt;__set_name('MyElementName');
 __PACKAGE__-&gt;__set_nillable(1);
 __PACKAGE__-&gt;__set_minOccurs(1);
 __PACKAGE__-&gt;__set_maxOccurs(1);
 __PACKAGE__-&gt;__set_ref(0);</code></pre><p>Now we create this XML schema definition type class:</p><pre><code> &lt;element name="MyElement2" ref="tns:MyElement"/&gt;
 package MyElement2;
 use strict;
 use Class::Std::Fast::Storable constructor =&gt; 'none';
 use base (
    'SOAP::WSDL::XSD::Typelib::Element',
    'MyElement'
 );
 __PACKAGE__-&gt;__set_name('MyElementName');
 __PACKAGE__-&gt;__set_nillable(0);
 __PACKAGE__-&gt;__set_ref(1);</code></pre><h2>NOTES</h2>
<ul> <li>type=&quot;Foo&quot; <p>Implemented via inheritance.</p> </li> <li>ref=&quot;Foo&quot; <p>Implemented via inheritance, too. Calling</p> <p>__PACKAGE__-&gt;_<b>_set_ref</b>(1) is highly encouraged, though it has no effect yet - it will probably be needed for serialization to XML Schema definitions some day.</p> </li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<ul> <li>minOccurs maxOccurs not implemented <p>These attributes are not yet supported, though they may be set as class properties via __PACKAGE__-&gt;__set_FOO methods.</p> </li> <li>'http://www.w3.org/2001/XMLSchema-instance prefix is hardcoded <p>The prefix for 'http://www.w3.org/2001/XMLSchema-instance (used as namespace for the {http://www.w3.org/2001/XMLSchema-instance}nil=&quot;true&quot; attribute is hardcoded as 'xsi'.</p> <p>You should definitely provide your XML envelope generator with the same prefix namespace combination (Default for SOAP::WSDL::Envelope).</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2004-2007 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 851 $
 $LastChangedBy: kutterma $
 $Id: Element.pm 851 2009-05-15 22:45:18Z kutterma $
 $HeadURL: https://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/XSD/Typelib/Element.pm $
</pre>
