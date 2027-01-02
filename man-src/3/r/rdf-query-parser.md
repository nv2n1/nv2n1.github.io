---
title: "RDF::Query::Parser(3)"
name: "rdf-query-parser"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-parser/"
description: "RDF::Query::Parser – Parser base class"
---

<p>RDF::Query::Parser – Parser base class</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Parser version 2.919.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new_literal ( $literal, $language, $datatype )&quot;</dt> 
<dd>Returns a new literal structure.</dd> 
<dt>&quot;new_variable ( $name )&quot;</dt> 
<dd>Returns a new variable structure.</dd> 
<dt>&quot;new_blank ( $name )&quot;</dt> 
<dd>Returns a new blank node structure.</dd> 
<dt>&quot;new_uri ( $uri )&quot;</dt> 
<dd>Returns a new variable structure.</dd> 
<dt>&quot;new_triple ( $s, $p, $o )&quot;</dt> 
<dd>Returns a new triple structure.</dd> 
<dt>&quot;new_unary_expression ( $operator, $operand )&quot;</dt> 
<dd>Returns a new unary expression structure.</dd> 
<dt>&quot;new_binary_expression ( $operator, @operands )&quot;</dt> 
<dd>Returns a new binary expression structure.</dd> 
<dt>&quot;new_function_expression ( $function, @operands )&quot;</dt> 
<dd>Returns a new function expression structure.</dd> 
<dt>&quot;new_alias_expression ( $alias, $expression )&quot;</dt> 
<dd>Returns a new alias expression structure.</dd> 
<dt>&quot;new_filter ( $filter_expr, $pattern )&quot;</dt> 
<dd>Returns a new filter structure.</dd> 
<dt>&quot;fail ( $error )&quot;</dt> 
<dd>Sets the current error to $error. <p>If the parser is in commit mode (by calling &quot;set_commit&quot;), throws a RDF::Query::Error::ParseError object. Otherwise returns &quot;undef&quot;.</p> </dd> 
<dt>&quot;error ()&quot;</dt> 
<dd>Returns the last error the parser experienced.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Williams &lt;gwilliams@cpan.org&gt;
</pre>
