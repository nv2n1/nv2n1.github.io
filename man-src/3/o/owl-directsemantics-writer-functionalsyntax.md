---
title: "OWL::DirectSemantics::Writer::FunctionalSyntax(3)"
name: "owl-directsemantics-writer-functionalsyntax"
section: "3"
letter: "o"
url: "/docs/linux/man/3-owl-directsemantics-writer-functionalsyntax/"
description: "OWL::DirectSemantics::Writer::FunctionalSyntax – Moose::Role providing functional syntax output"
---

<p>OWL::DirectSemantics::Writer::FunctionalSyntax – Moose::Role providing functional syntax output</p> <h2>DESCRIPTION</h2>
<p>This Moose::Role provides an &quot;fs&quot; method to output OWL Functional Syntax.</p>
<p>It requires the object or class it is composed with to provide &quot;element_name&quot; and &quot;fs_arguments&quot; methods.</p>
<p>&quot;element_name&quot; is essentially the name of the &quot;function&quot; the object represents, e.g. 'ClassAssertion'. &quot;fs_arguments&quot; returns a list of arguments included within the parentheses in the output - these may be literal strings, RDF::Trine::Node objects or may be other objects that have a &quot;OWL::DirectSemantics::Writer::FunctionalSyntax&quot; role.</p> <h2>SEE ALSO</h2>
<p>OWL::DirectSemantics, OWL::DirectSemantics::Element, RDF::Trine::Serializer::OwlFn.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
