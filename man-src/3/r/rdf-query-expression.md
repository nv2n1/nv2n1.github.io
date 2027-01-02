---
title: "RDF::Query::Expression(3)"
name: "rdf-query-expression"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-expression/"
description: "RDF::Query::Expression – Class for Expr expressions"
---

<p>RDF::Query::Expression – Class for Expr expressions</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Expression version 2.919.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $op, @operands )&quot;</dt> 
<dd>Returns a new Expr structure.</dd> 
<dt>&quot;construct_args&quot;</dt> 
<dd>Returns a list of arguments that, passed to this class' constructor, will produce a clone of this algebra pattern.</dd> 
<dt>&quot;op&quot;</dt> 
<dd>Returns the operator of the expression.</dd> 
<dt>&quot;operands&quot;</dt> 
<dd>Returns a list of the operands of the expression.</dd> 
<dt>&quot;sse&quot;</dt> 
<dd>Returns the SSE string for this algebra expression.</dd> 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the expression appropriate for display on the command line. This method is primarily used by the &quot;explain&quot; method of the subclasses of RDF::Query::Plan.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the expression as a nested set of plain data structures (no objects).</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type of this algebra expression.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
<dd>Returns a list of the variable names used in this algebra expression.</dd> 
<dt>&quot;nonaggregated_referenced_variables&quot;</dt> 
<dd>Returns a list of the variable names used in this algebra expression except those used as aliases for aggregate operations.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
