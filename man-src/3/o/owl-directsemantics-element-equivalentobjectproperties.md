---
title: "OWL::DirectSemantics::Element::EquivalentObjectProperties(3)"
name: "owl-directsemantics-element-equivalentobjectproperties"
section: "3"
letter: "o"
url: "/docs/linux/man/3-owl-directsemantics-element-equivalentobjectproperties/"
description: "OWL::DirectSemantics::Element::EquivalentObjectProperties – represents an OWL EquivalentObjectProperties"
---

<p>OWL::DirectSemantics::Element::EquivalentObjectProperties – represents an OWL EquivalentObjectProperties</p> <h2>DESCRIPTION</h2>
<p>This class represents the EquivalentObjectProperties element in OWL Direct Semantics.</p>
<p>This class inherits from OWL::DirectSemantics::Element.</p>
<p>It does the OWL::DirectSemantics::Writer::FunctionalSyntax and OWL::DirectSemantics::Writer::Dump roles.</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;annotations&quot;</dt> 
<dd>A list of annotations associated with this object. The value is a ArrayRef.</dd> 
<dt>&quot;props&quot;</dt> 
<dd>The properties. The value is a ArrayRef[RDF::Trine::Node]. This is a required attribute.</dd>
</dl> <h2>SEE ALSO</h2>
<p>OWL::DirectSemantics, OWL::DirectSemantics::Element.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
