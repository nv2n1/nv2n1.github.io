---
title: "RDF::Query::Node::Blank(3)"
name: "rdf-query-node-blank"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-node-blank/"
description: "RDF::Query::Node::Blank – RDF Node class for blank nodes"
---

<p>RDF::Query::Node::Blank – RDF Node class for blank nodes</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Node::Blank version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Node and RDF::Trine::Node::Blank classes.</p>
<dl> 
<dt>&quot;new ( [ $name ] )&quot;</dt> 
<dd>Returns a new Blank node object. If $name is supplied, it will be used as the blank node identifier. Otherwise a time-based identifier will be generated and used.</dd> 
<dt>&quot;as_sparql&quot;</dt> 
<dd>Returns the SPARQL string for this node.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the query as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;make_distinguished_variable&quot;</dt> 
<dd>Returns a new variable based on this blank node.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
