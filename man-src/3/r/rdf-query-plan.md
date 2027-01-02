---
title: "RDF::Query::Plan(3)"
name: "rdf-query-plan"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-query-plan/"
description: "RDF::Query::Plan – Executable query plan nodes."
---

<p>RDF::Query::Plan – Executable query plan nodes.</p> <h2>VERSION</h2>
<p>This document describes RDF::Query::Plan version 2.919.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
 
<dt>&quot;execute ( $execution_context )&quot;</dt> 
 
<dt>&quot;next&quot;</dt> 
 
<dt>&quot;get_all&quot;</dt> 
<dd>Returns all remaining rows.</dd> 
<dt>&quot;close&quot;</dt> 
 
<dt>&quot;state ( [ $state ] )&quot;</dt> 
<dd>Returns the current state of the plan (either READY, OPEN, or CLOSED). If $state is provided, updates the plan to a new state.</dd> 
<dt>&quot;logging_keys&quot;</dt> 
 
<dt>&quot;explain&quot;</dt> 
<dd>Returns a string serialization of the query plan appropriate for display on the command line.</dd> 
<dt>&quot;sse&quot;</dt> 
 
<dt>&quot;serialize&quot;</dt> 
<dd>Return a serialization of the query plan.</dd> 
<dt>&quot;delegate&quot;</dt> 
<dd>Returns the delegate object if available.</dd> 
<dt>&quot;referenced_variables&quot;</dt> 
<dd>Returns a list of variable names that are referenced by this plan.</dd> 
<dt>&quot;as_iterator ( $context )&quot;</dt> 
<dd>Returns an RDF::Trine::Iterator object for the current (already executed) plan.</dd> 
<dt>&quot;is_update&quot;</dt> 
<dd>Returns true if the plan represents an update operation.</dd> 
<dt>&quot;label ( $label =&gt; $value )&quot;</dt> 
<dd>Sets the named $label to $value for this plan object. If no $value is given, returns the current label value, or undef if none exists.</dd> 
<dt>&quot;graph_labels&quot;</dt> 
 
<dt>&quot;generate_plans ( $algebra, $execution_context, %args )&quot;</dt> 
<dd>Returns a list of equivalent query plan objects for the given algebra object.</dd> 
<dt>&quot;plan_node_name&quot;</dt> 
<dd>Returns the string name of this plan node, suitable for use in serialization.</dd> 
<dt>&quot;plan_prototype&quot;</dt> 
<dd>Returns a list of scalar identifiers for the type of the content (children) nodes of this plan node. These identifiers are recognized:  <pre> * 'A' - An RDF::Query::Algebra object
 * 'b' - A boolean integer value (0 or 1)
 * 'E' - An expression (either an RDF::Query::Expression object or an RDF node)
 * 'i' - An integer
 * 'J' - A valid Project node (an RDF::Query::Expression object or an Variable node)
 * 'N' - An RDF node
 * 'P' - A RDF::Query::Plan object
 * 'q' - A RDF::Query object
 * 'Q' - An RDF::Trine::Statement::Quad object
 * 's' - A string
 * 'T' - An RDF::Trine::Statement object
 * 'u' - A valid URI string
 * 'V' - A variable binding set (an object of type RDF::Query::VariableBindings)
 * 'w' - A bareword string
 * 'W' - An RDF node or wildcard ('*')
 * '*X' - A list of X nodes (where X is another identifier scalar)
 * '\X' - An array reference of X nodes (where X is another identifier scalar)
    </pre> </dd> 
<dt>&quot;plan_node_data&quot;</dt> 
<dd>Returns the data for this plan node that corresponds to the values described by the signature returned by &quot;plan_prototype&quot;.</dd> 
<dt>&quot;subplans_of_type ( $type [, $block] )&quot;</dt> 
<dd>Returns a list of Plan objects matching $type (tested with &quot;isa&quot;). If $block is given, then matching stops descending a subtree if the current node is of type $block, continuing matching on other subtrees. This list includes the current plan object if it matches $type, and is generated in infix order.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Gregory Todd Williams &lt;gwilliams@cpan.org&gt;
</pre>
