---
title: "RDF::NS::Trine(3)"
name: "rdf-ns-trine"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-ns-trine/"
description: "RDF::NS::Trine – Popular RDF namespace prefixes from prefix.cc as RDF::Trine nodes"
---

<p>RDF::NS::Trine – Popular RDF namespace prefixes from prefix.cc as RDF::Trine nodes</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::NS::Trine;
  use constant NS =&gt; RDF::NS::Trine-&gt;new('20230619');
  NS-&gt;foaf_Person;        # iri('http://xmlns.com/foaf/0.1/Person')
  NS-&gt;uri('foaf:Person);  #  same RDF::Trine::Node::Resource
  NS-&gt;foaf_Person-&gt;uri;   # http://xmlns.com/foaf/0.1/Person
  NS-&gt;_;                  # RDF::Trine::Node::Blank
  NS-&gt;_abc;               # blank node with id 'abc'
  NS-&gt;uri('_:abc');       # same</code></pre><h2>DESCRIPTION</h2>
<p>RDF::NS::Trine works like RDF::NS but it returns instances of RDF::Trine::Node::Resource (or RDF::Trine::Node::Blank) instead of strings.</p>
<p>Before using this module, make sure to install RDF::Trine, which is not installed automatically together with RDF::NS!</p> <h2>ADDITIONAL METHODS</h2> <h3>BLANK ( [ $short ] )</h3>
<p>Returns a new RDF::Trine::Node::Blank.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013- by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
