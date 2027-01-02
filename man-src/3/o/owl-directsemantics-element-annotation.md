---
title: "OWL::DirectSemantics::Element::Annotation(3)"
name: "owl-directsemantics-element-annotation"
section: "3"
letter: "o"
url: "/docs/linux/man/3-owl-directsemantics-element-annotation/"
description: "OWL::DirectSemantics::Element::Annotation – represents an OWL Annotation"
---

<p>OWL::DirectSemantics::Element::Annotation – represents an OWL Annotation</p> <h2>DESCRIPTION</h2>
<p>This class represents the Annotation element in OWL Direct Semantics.</p>
<p>This class inherits from OWL::DirectSemantics::Element.</p>
<p>It does the OWL::DirectSemantics::Writer::FunctionalSyntax and OWL::DirectSemantics::Writer::Dump roles.</p> <h3>Attributes</h3>
<dl> 
<dt>&quot;annotations&quot;</dt> 
<dd>A list of annotations associated with this object. The value is a ArrayRef.</dd> 
<dt>&quot;property&quot;</dt> 
<dd>The property. The value is a RDF::Trine::Node. This is a required attribute.</dd> 
<dt>&quot;source&quot;</dt> 
<dd>This is used pretty inconsistently. Don't rely on it. The value is a RDF::Trine::Node.</dd> 
<dt>&quot;target&quot;</dt> 
<dd>The object/target/value of the annotation. The value is a RDF::Trine::Node. This is a required attribute.</dd>
</dl> <h2>SEE ALSO</h2>
<p>OWL::DirectSemantics, OWL::DirectSemantics::Element.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
