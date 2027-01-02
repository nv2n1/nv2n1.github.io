---
title: "RDF::Redland::Query(3)"
name: "rdf-redland-query"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rdf-redland-query/"
description: "RDF::Redland::Query – Redland RDF Syntax Query Class"
---

<p>RDF::Redland::Query – Redland RDF Syntax Query Class</p> <h2>SYNOPSIS</h2>
<pre><code>  use RDF::Redland;
  ...
  my $query=new RDF::Redland::Query($query_string); # default query language
  my $results=$query-&gt;execute($model);
  # or my $results=$model-&gt;query_execute($query);
  while(!$results-&gt;finished) {
    for (my $i=0; $i &lt; $results-&gt;bindings_count(); $i++) {
      my $name=$results-&gt;binding_name($i);
      my $value=$results-&gt;binding_value($i);
      # ... do something with the results
    }
    $results-&gt;next_result;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents queries of various syntaxes over an RDF::Redland::Model returning a sequence of results that (currently) bind variable names to RDF::Redland::Node values.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new QUERY-STRING [BASE-URI [QUERY-LANG-URI [QUERY-LANG]]]</dt> 
<dd>Create a new RDF::Redland::Query object for a query string <i>QUERY-STRING</i> with optional base URI <i>BASE-URI</i> IN QUERY language <i>QUERY-LANG</i> or query language URI <i>QUERY-LANG-URI</i> (both can be undef). If <i>QUERY-LANG-URI</i> is omitted, the current directory is used as the base URI. If <i>QUERY-LANG-NAME</i> is undef, the default query language &quot;rdql&quot; is used. If <i>BASE-URI</i> is omitted, no base URI is used.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>execute MODEL</dt> 
<dd>Run the query against model <i>MODEL</i> returning a RDF::Redland::QueryResults object or undef on failure.</dd>
</dl> <h2>SEE ALSO</h2>
<p>RDF::Redland::QueryResults</p> <h2>AUTHOR</h2>
<p>Dave Beckett - http://www.dajobe.org/</p>
