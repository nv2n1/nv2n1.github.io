---
title: "XML::Easy::Transform(3)"
name: "xml-easy-transform"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-easy-transform/"
description: "XML::Easy::Tranform – XML processing with a clean interface"
---

<p>XML::Easy::Tranform – XML processing with a clean interface</p> <h2>DESCRIPTION</h2>
<p>The &quot;XML::Easy::Transform::&quot; namespace exists to contain modules that perform transformations on XML documents, or parts thereof, in the form of XML::Easy::Element and XML::Easy::Content nodes.</p>
<p>XML::Easy is a collection of modules relating to the processing of XML data. It includes functions to parse and serialise the standard textual form of XML. When XML data is not in text form, XML::Easy processes it in an abstract syntax-neutral form, as a collection of linked Perl objects. This in-program data format shields XML users from the infelicities of XML syntax. Modules under the &quot;XML::Easy::Transform::&quot; namespace operate on XML data in this abstract structured form, not on textual XML.</p>
<p>A transformation on XML data should normally be presented in the form of a function, which takes an XML::Easy::Element node as its main parameter, and returns an XML::Easy::Element node (or &quot;die&quot;s on error). The input node and output node each represent the root element of the XML document (or fragment thereof) being transformed. These nodes, of course, contain subordinate nodes, according to the structure of the XML data. A reference to the top node is all that is required to effectively pass the whole document.</p> <h2>OTHER DISTRIBUTIONS</h2>
<p>CPAN distributions under this namespace are:</p>
<dl> 
<dt>XML::Easy::Transform::RationalizeNamespacePrefixes</dt> 
<dd>Manages XML Namespaces by hoisting all namespace declarations to the root of a document.</dd>
</dl> <h2>SEE ALSO</h2>
<p>XML::Easy</p> <h2>AUTHOR</h2>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009, 2010, 2011, 2017 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
