---
title: "RDF::Query::Federate(3)"
name: "rdf-query-federate"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-federate/"
description: "RDF::Query::Federate – A subclass of RDF::Query for efficient federated query execution."
---

<p>RDF::Query::Federate – A subclass of RDF::Query for efficient federated query execution.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Federate version 2.919.</p> <h2>STATUS</h2>
<p>This module's API and functionality should be considered deprecated. If you need functionality that this module provides, please get in touch &lt;http://www.perlrdf.org/&gt;.</p> <h2>SYNOPSIS</h2>
<pre><code> my $service = RDF::Query::ServiceDescription-&gt;new( $url );
 my $query = new RDF::Query::Federate ( $sparql );
 $query-&gt;add_service( $service );
 my $stream = $query-&gt;execute();</code></pre><h2>DESCRIPTION</h2>
<p>...</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $query, \%options )&quot;</dt> 
 
<dt>&quot;new ( $query, $base_uri, $languri, $lang )&quot;</dt> 
<dd>Returns a new RDF::Query::Federate object for the specified $query. The query language defaults to SPARQLP, but may be set specifically by specifying either $languri or $lang, whose acceptable values are:  <pre>  $lang: 'rdql', 'sparql11', or 'sparql'
  $languri: 'http://www.w3.org/TR/rdf-sparql-query/', or 'http://jena.hpl.hp.com/2003/07/query/RDQL'
    </pre> </dd> 
<dt>&quot;add_service ( $service_description )&quot;</dt> 
<dd>Adds the service described by $service_description to the query's list of data sources.</dd> 
<dt>&quot;services&quot;</dt> 
 
<dt>&quot;algebra_fixup ( $algebra, $bridge, $base_uri, $ns )&quot;</dt> 
<dd>Called in the fixup method of ::Algebra classes, returns either an optimized ::Algebra object ready for execution, or undef (in which case it will be prepared for execution by the ::Algebra::* class itself.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
