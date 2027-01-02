---
title: "RDF::Query::VariableBindings(3)"
name: "rdf-query-variablebindings"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-variablebindings/"
description: "RDF::Query::VariableBindings – Variable bindings"
---

<p>RDF::Query::VariableBindings – Variable bindings</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::VariableBindings version 2.919.</p> <h2>METHODS</h2>
<p>Beyond the methods documented below, this class inherits methods from the RDF::Trine::VariableBindings class.</p>
<dl> 
<dt>&quot;new ( \%bindings )&quot;</dt> 
 
<dt>&quot;sse ( \%context, $indent )&quot;</dt> 
 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the variable bindings appropriate for display on the command line.</dd> 
<dt>&quot;as_hash&quot;</dt> 
<dd>Returns the variable bindings as a nested set of plain data structures (no objects).</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
