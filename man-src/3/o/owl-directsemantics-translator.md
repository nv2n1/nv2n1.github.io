---
title: "OWL::DirectSemantics::Translator(3)"
name: "owl-directsemantics-translator"
section: "3"
letter: "o"
url: "/docs/linux/man/3-owl-directsemantics-translator/"
description: "OWL::DirectSemantics::Translator – lift an OWL2 model from an RDF model"
---

<p>OWL::DirectSemantics::Translator – lift an OWL2 model from an RDF model</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Trine;
  my $model = RDF::Trine::Model-&gt;temporary_model;
  RDF::Trine::Mode-&gt;parse_url_into_model($url, $model);
  
  use OWL::DirectSemantics;
  my $translator = OWL::DirectSemantics::Translator-&gt;new;
  my $ontology   = $translator-&gt;translate($model);</code></pre><h2>DESCRIPTION</h2>
<p>This translator is only about 90% complete.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates a new translator object, primed and ready for action!</dd>
</dl> <h3>Method</h3>
<dl> 
<dt>&quot;translate($model [,$ontology_node])&quot;</dt> 
<dd>Translates the data in the RDF::Trine::Model provided into OWL, returning an OWL::DirectSemantics::Element::Ontology object. The model is generally assumed to contain a single ontology. <p>$ontology_node is an optional RDF::Trine::Node object containing the ontology's URIor blank node identifier.</p> <p>$model <b>will be modified</b> by the translation process. Any triples translated to OWL are removed from the model. Any triples remaining are ones that could not be translated. (If the model provided is OWL DL-compatible, there <i>should</i> be no triples remaining after translation.)</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>OWL::DirectSemantics.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2012 Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
