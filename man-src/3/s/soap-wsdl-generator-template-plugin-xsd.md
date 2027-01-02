---
title: "SOAP::WSDL::Generator::Template::Plugin::XSD(3)"
name: "soap-wsdl-generator-template-plugin-xsd"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soap-wsdl-generator-template-plugin-xsd/"
description: "SOAP::WSDL::Generator::Template::Plugin::XSD – Template plugin for the XSD generator"
---

<p>SOAP::WSDL::Generator::Template::Plugin::XSD – Template plugin for the XSD generator</p> <h2>METHODS</h2> <h3>perl_name</h3>
<pre> XSD.perl_name(element.get_name);
</pre>
<p>Converts a XML name into a valid perl name (valid for subroutines, variables or the like).</p>
<p>perl_name takes a crude approach by just replacing . and - (dot and dash) with a underscore. This may or may not be sufficient, and may or may not provoke collisions in your XML names.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2008 Martin Kutter.</p>
<p>This file is part of SOAP-WSDL. You may distribute/modify it under the same terms as perl itself</p> <h2>AUTHOR</h2>
<p>Martin Kutter &lt;martin.kutter fen-net.de&gt;</p> <h2>REPOSITORY INFORMATION</h2>
<pre> $Rev: 564 $
 $LastChangedBy: kutterma $
 $Id: ComplexType.pm 564 2008-02-23 13:31:39Z kutterma $
 $HeadURL: http://soap-wsdl.svn.sourceforge.net/svnroot/soap-wsdl/SOAP-WSDL/trunk/lib/SOAP/WSDL/XSD/Typelib/ComplexType.pm $
</pre>
