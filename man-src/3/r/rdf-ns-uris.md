---
title: "RDF::NS::URIS(3)"
name: "rdf-ns-uris"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-ns-uris/"
description: "RDF::NS::URIS – Popular RDF namespace prefixes from prefix.cc as URI objects"
---

<p>RDF::NS::URIS – Popular RDF namespace prefixes from prefix.cc as URI objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::NS::URIS;
  use constant NS =&gt; RDF::NS::URIS-&gt;new('20230619');
  NS-&gt;foaf_Person;             # an URI object
  NS-&gt;uri('foaf:Person);       # same
  NS-&gt;foaf_Person-&gt;as_string;  # http://xmlns.com/foaf/0.1/Person</code></pre><h2>DESCRIPTION</h2>
<p>RDF::NS::URIS works like RDF::NS but it returns instances of URI instead of plain strings. You must have installed module URI to use this package.</p> <h2>SEE ALSO</h2>
<p>URI::NamespaceMap</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013- by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
