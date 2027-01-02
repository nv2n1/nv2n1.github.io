---
title: "RDF::SN(3)"
name: "rdf-sn"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-sn/"
description: "RDF::SN – Short names for URIs with prefixes from prefix.cc"
---

<p>RDF::SN – Short names for URIs with prefixes from prefix.cc</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::SN;
  $abbrev = RDF::SN-&gt;new('20230619');
  $abbrev-&gt;qname('http://www.w3.org/2000/01/rdf-schema#type'); # rdfs:type</code></pre><h2>DESCRIPTION</h2>
<p>This module supports abbreviating URIs as short names (aka qualified names), so its the counterpart of RDF::NS.</p> <h3>new( [ $ns ] )</h3>
<p>Create a lookup hash from a mapping hash of namespace URIs to prefixes (RDF::NS). If multiple prefixes exist, the shortest is used. If multiple prefixes with same length exist, the first in alphabetical order is used.</p> <h3>qname( $uri )</h3>
<p>Returns a prefix and local name (as list in list context, concatenated by &quot;:&quot; in scalar context) if the URI can be abbreviated with given namespaces.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013- by Jakob Voß.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
