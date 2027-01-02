---
title: "RDF::Trine::Serializer::OwlFn(3)"
name: "rdf-trine-serializer-owlfn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-serializer-owlfn/"
description: "RDF::Trine::Serializer::OwlFn – OWL Functional Syntax Serializer"
---

<p>RDF::Trine::Serializer::OwlFn – OWL Functional Syntax Serializer</p> <h2>SYNOPSIS</h2>
<pre><code>        use RDF::Trine;
        my $ser = RDF::Trine::Serializer-&gt;new('owlfn');
        print $ser-&gt;serialize_model_to_string($model);</code></pre><h2>DESCRIPTION</h2> <h3>Methods</h3>
<p>This class inherits methods from the RDF::Trine::Serializer class.</p> <h2>SEE ALSO</h2>
<p>RDF::Closure, RDF::Trine::Parser::OwlFn.</p>
<p>&lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
