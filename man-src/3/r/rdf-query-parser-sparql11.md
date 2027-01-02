---
title: "RDF::Query::Parser::SPARQL11(3)"
name: "rdf-query-parser-sparql11"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-parser-sparql11/"
description: "RDF::Query::Parser::SPARQL11 – SPARQL 1.1 Parser."
---

<p>RDF::Query::Parser::SPARQL11 – SPARQL 1.1 Parser.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Parser::SPARQL11 version 2.919.</p> <h2>SYNOPSIS</h2>
<pre><code> use RDF::Query::Parser::SPARQL11;
 my $parser     = RDF::Query::Parser::SPARQL11-&gt;new();
 my $iterator = $parser-&gt;parse( $query, $base_uri );</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Query::Parser class.</p>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Returns a new SPARQL 1.1 parser object.</dd> 
<dt>&quot;parse ( $query, $base_uri, $update_flag )&quot;</dt> 
<dd>Parses the $query, using the given $base_uri. If $update_flag is true, the query will be parsed allowing SPARQL 1.1 Update statements.</dd> 
<dt>&quot;parse_pattern ( $pattern, $base_uri, \%namespaces )&quot;</dt> 
<dd>Parses the $pattern, using the given $base_uri and returns a RDF::Query::Algebra pattern.</dd> 
<dt>&quot;parse_expr ( $pattern, $base_uri, \%namespaces )&quot;</dt> 
<dd>Parses the $pattern, using the given $base_uri and returns a RDF::Query::Expression pattern.</dd> 
<dt>&quot;error&quot;</dt> 
<dd>Returns the error encountered during the last parse.</dd>
</dl>
