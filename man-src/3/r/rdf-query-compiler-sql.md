---
title: "RDF::Query::Compiler::SQL(3)"
name: "rdf-query-compiler-sql"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-compiler-sql/"
description: "RDF::Query::Compiler::SQL – Compile a SPARQL query directly to SQL."
---

<p>RDF::Query::Compiler::SQL – Compile a SPARQL query directly to SQL.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Compiler::SQL version 2.919.</p> <h2>STATUS</h2>
<p>This module's API and functionality should be considered deprecated. If you need functionality that this module provides, please get in touch &lt;http://www.perlrdf.org/&gt;.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new ( $parse_tree )&quot;</dt> 
<dd>Returns a new compiler object.</dd> 
<dt>&quot;compile ()&quot;</dt> 
<dd>Returns a SQL query string for the specified parse tree.</dd> 
<dt>&quot;emit_select&quot;</dt> 
<dd>Returns a SQL query string representing the query.</dd> 
<dt>&quot;limit_clause&quot;</dt> 
<dd>Returns a SQL LIMIT clause, or an empty string if the query does not need limiting.</dd> 
<dt>&quot;order_by_clause&quot;</dt> 
<dd>Returns a SQL ORDER BY clause, or an empty string if the query does not use ordering.</dd> 
<dt>&quot;variable_columns ( $var )&quot;</dt> 
<dd>Given a variable name, returns the set of column aliases that store the values for the column (values for Literals, URIs, and Blank Nodes).</dd> 
<dt>&quot;add_variable_values_joins&quot;</dt> 
<dd>Modifies the query by adding LEFT JOINs to the tables in the database that contain the node values (for literals, resources, and blank nodes).</dd> 
<dt>&quot;patterns2sql ( \@triples, \$level, %args )&quot;</dt> 
<dd>Builds the SQL query in instance data from the supplied @triples. $level is used as a unique identifier for recursive calls. <p>%args may contain callback closures for the following keys:</p>  <pre>  'where_hook'
  'from_hook'
    </pre> <p>When present, these closures are used to add SQL FROM and WHERE clauses to the query instead of adding them directly to the object's instance data.</p> </dd> 
<dt>&quot;expr2sql ( $expression, \$level, %args )&quot;</dt> 
<dd>Returns a SQL expression for the supplied query $expression. $level is used as a unique identifier for recursive calls. <p>%args may contain callback closures for the following keys:</p>  <pre>  'where_hook'
  'from_hook'
    </pre> <p>When present, these closures are used to add necessary SQL FROM and WHERE clauses to the query.</p> </dd> 
<dt>&quot;_mysql_hash ( $data )&quot;</dt> 
<dd>Returns a hash value for the supplied $data string. This value is computed using the same algorithm that Redland's mysql storage backend uses.</dd> 
<dt>&quot;_mysql_node_hash ( $node )&quot;</dt> 
<dd>Returns a hash value (computed by &quot;_mysql_hash&quot; for the supplied $node. The hash value is based on the string value of the node and the node type.</dd> 
<dt>&quot;qualify_uri ( $uri )&quot;</dt> 
<dd>Returns a fully qualified URI from the supplied $uri. $uri may already be a qualified URI, or a parse tree for a qualified URI or QName. If $uri is a QName, the namespaces defined in the query parse tree are used to fully qualify.</dd> 
<dt>&quot;add_function ( $uri, $function )&quot;</dt> 
<dd>Associates the custom function $function (a CODE reference) with the specified URI, allowing the function to be called by query FILTERs.</dd> 
<dt>&quot;get_function ( $uri )&quot;</dt> 
<dd>If $uri is associated with a query function, returns a CODE reference to the function. Otherwise returns &quot;undef&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Williams &lt;gwilliams@cpan.org&gt;
</pre>
