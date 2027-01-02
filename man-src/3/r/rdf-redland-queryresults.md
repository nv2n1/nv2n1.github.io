---
title: "RDF::Redland::QueryResults(3)"
name: "rdf-redland-queryresults"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-queryresults/"
description: "RDF::Redland::QueryResults – Redland RDF Syntax Query Results Class"
---

<p>RDF::Redland::QueryResults – Redland RDF Syntax Query Results Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  ...
  my $query=new RDF::Redland::Query("query string", undef, undef, "sparql");
  my $results=$model-&gt;query_execute($query);
  # or my $results=$query-&gt;execute($model);
  while(!$results-&gt;finished) {
    for (my $i=0; $i &lt; $results-&gt;bindings_count(); $i++) {
      my $name=$results-&gt;binding_name($i);
      my $value=$results-&gt;binding_value($i);
      # ... do something with the results
    }
    $results-&gt;next_result;
  }</code></pre><p>The $results in the example is an object of class RDF::Redland::QueryResults.</p><h2>DESCRIPTION</h2>
<p>This class represents queries of various syntaxes over an RDF::Redland::Model returning a sequence of results that bind variable names to RDF::Redland::Node values.</p> <h2>CONSTRUCTOR</h2>
<p>There are no public constructors.</p> <h2>METHODS</h2>
<dl> 
<dt>count</dt> 
<dd>Return the number of current results from the query.</dd> 
<dt>finished</dt> 
<dd>Return non-0 if the results have been exhausted.</dd> 
<dt>binding_name INDEX</dt> 
<dd>Get the name of variable binding <i>INDEX</i> in the array of variable names.</dd> 
<dt>binding_names</dt> 
<dd>Get the names all of the variable bindings as an array.</dd> 
<dt>binding_value INDEX</dt> 
<dd>Get the value of the variable binding <i>INDEX</i> in the current query result.</dd> 
<dt>binding_values</dt> 
<dd>Get the values of all of the variable bindings in the current query result.</dd> 
<dt>binding_value_by_name NAME</dt> 
<dd>Get the value of the variable binding <i>NAME</i> in the current query result.</dd> 
<dt>bindings</dt> 
<dd>Get the variable names and values of the current query result as a hash</dd> 
<dt>bindings_count</dt> 
<dd>Return the number of variable bindings.</dd> 
<dt>next_result</dt> 
<dd>Move to the next query result.</dd> 
<dt>as_stream</dt> 
<dd>Return a new RDF::Redland::Stream object representing the query results as an RDF Graph.</dd> 
<dt>to_string [FORMAT-URI [BASE-URI]]</dt> 
<dd>Serialize to a string syntax in format <i>FORMAT-URI</i> using the optional <i>BASE-URI</i>. The default format when none is given is determined by librdf_query_results_to_string.</dd> 
<dt>is_bindings</dt> 
<dd>Return non-0 if the query results format is variable bindings</dd> 
<dt>is_boolean</dt> 
<dd>Return non-0 if the query results format is a boolean</dd> 
<dt>is_graph</dt> 
<dd>Return non-0 if the query results format is an RDF graph</dd> 
<dt>get_boolean</dt> 
<dd>Get the boolean query result; non-0 is true.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::Query</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
