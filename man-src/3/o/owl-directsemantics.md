---
title: "OWL::DirectSemantics(3)"
name: "owl-directsemantics"
section: "3"
letter: "o"
url: "/docs/linux/man/3-owl-directsemantics/"
description: "OWL::DirectSemantics – representation of the direct semantics of OWL2"
---

<p>OWL::DirectSemantics – representation of the direct semantics of OWL2</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Trine;
  my $model = RDF::Trine::Model-&gt;temporary_model;
  RDF::Trine::Mode-&gt;parse_url_into_model($url, $model);
  
  use OWL::DirectSemantics;
  my $translator = OWL::DirectSemantics::Translator-&gt;new;
  my $ontology   = $translator-&gt;translate($model);
  
  foreach my $ax ($ontology-&gt;axioms)
  {
    if ($ax-&gt;element_name eq 'ClassAssertion')
    {
      printf("%s is of type %s.\n", $ax-&gt;node, $ax-&gt;class);
    }
  }
  
  print "The following data couldn't be translated to OWL:\n";
  print RDF::Trine::Serializer
    -&gt;new('ntriples')
    -&gt;serialize_model_to_string($model);</code></pre><h2>DESCRIPTION</h2>
<p>This distribution provides a basic framework for representing the OWL 2 direct semantics model, and a translator to build that model from an RDF-based model.</p> <h2>SEE ALSO</h2>
<p>OWL::DirectSemantics::Translator, OWL::DirectSemantics::Element, RDF::Trine::Serializer::OwlFn.</p>
<p>RDF::Closure, RDF::Trine::Parser::OwlFn.</p>
<p>RDF::Trine, RDF::Query, &lt;http://www.perlrdf.org/&gt;.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
