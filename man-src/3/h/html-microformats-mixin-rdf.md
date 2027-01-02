---
title: "HTML::Microformats::Mixin::RDF(3)"
name: "html-microformats-mixin-rdf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-microformats-mixin-rdf/"
description: "HTML::Microformats::Mixin::RDF – RDF output mixin"
---

<p>HTML::Microformats::Mixin::RDF – RDF output mixin</p> <h2>DESCRIPTION</h2>
<p>HTML::Microformats::Mixin::RDF provides some utility code for microformat modules to more easily output RDF. It includes methods &quot;_simple_rdf&quot; which takes an RDF::Trine model as a parameter and adds some basic triples to it based on the object's format signature; and &quot;_make_literal&quot; taking either a string plus datatype as parameters, or any of the HTML::Microformats::Datatype objects, returning an RDF::Trine::Node::Literal.</p>
<p>HTML::Microformats::Format inherits from this module, so by extension, all the microformat modules do too.</p> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Microformats</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright 2008-2010 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
