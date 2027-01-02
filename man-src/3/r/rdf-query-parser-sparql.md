---
title: "RDF::Query::Parser::SPARQL(3)"
name: "rdf-query-parser-sparql"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-parser-sparql/"
description: "RDF::Query::Parser::SPARQL – SPARQL Parser."
---

<p>RDF::Query::Parser::SPARQL – SPARQL Parser.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Parser::SPARQL version 2.919.</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Query::Parser::SPARQL;
 my $parser     = RDF::Query::Parser::SPARQL-&gt;new();
 my $iterator = $parser-&gt;parse( $query, $base_uri );</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Parser class.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new Turtle parser.</dd> 
<dt>&quot;parse ( $query, $base_uri )&quot;</dt> 
<dd>Parses the $query, using the given $base_uri.</dd> 
<dt>&quot;parse_pattern ( $pattern, $base_uri, \%namespaces )&quot;</dt> 
<dd>Parses the $pattern, using the given $base_uri and returns a RDF::Query::Algebra pattern.</dd> 
<dt>&quot;parse_expr ( $pattern, $base_uri, \%namespaces )&quot;</dt> 
<dd>Parses the $pattern, using the given $base_uri and returns a RDF::Query::Expression pattern.</dd> 
<dt>&quot;error&quot;</dt> 
<dd>Returns the error encountered during the last parse.</dd>
</dl>
