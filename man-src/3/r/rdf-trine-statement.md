---
title: "RDF::Trine::Statement(3)"
name: "rdf-trine-statement"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-trine-statement/"
description: "RDF::Trine::Statement – Class for triples and triple patterns"
---

<p>RDF::Trine::Statement – Class for triples and triple patterns</p> <h2>VERSION</h2>
<p>This document describes RDF::Trine::Statement version 1.019</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $s, $p, $o )&quot;</dt> 
<dd>Returns a new Triple structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;nodes&quot;</dt> 
<dd>Returns the subject, predicate and object of the triple pattern.</dd> 
<dt>&quot;node_names&quot;</dt> 
<dd>Returns the method names for accessing the nodes of this statement.</dd> 
<dt>&quot;subject&quot;</dt> 
<dd>Returns the subject node of the triple pattern.</dd> 
<dt>&quot;predicate&quot;</dt> 
<dd>Returns the predicate node of the triple pattern.</dd> 
<dt>&quot;object&quot;</dt> 
<dd>Returns the object node of the triple pattern.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>Returns the statement in a string form.</dd> 
<dt>&quot;has_blanks&quot;</dt> 
<dd>Returns true if any of the nodes in this statement are blank nodes.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;from_sse ( $string, $context )&quot;</dt> 
<dd>Parses the supplied SSE-encoded string and returns a RDF::Trine::Statement object.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type of this algebra expression.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
<dd>Returns a list of the variable names used in this algebra expression.</dd> 
<dt>&quot;definite_variables&quot;</dt> 
<dd>Returns a list of the variable names that will be bound after evaluating this algebra expression.</dd> 
<dt>&quot;clone&quot;</dt> 
 
<dt>&quot;bind_variables ( \%bound )&quot;</dt> 
<dd>Returns a new algebra pattern with variables named in %bound replaced by their corresponding bound values.</dd> 
<dt>&quot;subsumes ( $statement )&quot;</dt> 
<dd>Returns true if this statement will subsume the $statement when matched against a triple store.</dd> 
<dt>&quot;from_redland ( $statement )&quot;</dt> 
<dd>Given a RDF::Redland::Statement object, returns a perl-native RDF::Trine::Statement object.</dd> 
<dt>&quot;rdf_compatible&quot;</dt> 
<dd>Returns true if and only if the statement can be expressed in RDF. That is, the subject of the statement must be a resource or blank node; the predicate must be a resource; and the object must be a resource, blank node or literal. <p>RDF::Trine::Statement does allow statements to be created which cannot be expressed in RDF - for instance, statements including variables.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/perlrdf/issues&gt;.</p> <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006-2012 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
