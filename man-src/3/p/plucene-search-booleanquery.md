---
title: "Plucene::Search::BooleanQuery(3)"
name: "plucene-search-booleanquery"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-booleanquery/"
description: "Plucene::Search::BooleanQuery – a boolean query"
---

<p>Plucene::Search::BooleanQuery – a boolean query</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Search::Query
        $query-&gt;add(Plucene::Search::Query $query, $required, $prohibited);
        $query-&gt;normalize($norm);
        
        my        @clauses = $query-&gt;clauses;
        my $sum_sq_weights = $query-&gt;sum_squared_weights($searcher);
        my      $as_string = $query-&gt;to_string($field);</code></pre><h2>DESCRIPTION</h2>
<p>A query that matches documents matching boolean combinations of other queries, typically TermQuerys or PhraseQuery</p>
<p>A boolean query represents a composite query that may contains subqueries of arbitrary nesting level and with composition rules such as 'and', 'or' or 'not'.</p>
<p>Boolean queries are represented in Plucene API by instances of the BooleanQuery class. Each BooleanQuery object contains a list of subqueries that are linked using instances of the adaptor class BooleanClause. The subqueries may be of any Query type such as term query, phrase query and nested boolean queries.</p>
<p>Each sub query of a boolean query has two binary qualifiers that controls how its super query is matched. These qualifiers are</p>
<ul> <li>prohibited - when this flag is set, the matching status of the subquery is negated such that the query is considered as a match only when the sub query does not match.</li> <li>required - when this flag is set, the sub query is required to match (or not to match if its 'prohibited' flag is set) for the super query to match. This this is a necessary but not sufficient condition for the super query to match.</li>
</ul> <h2>METHODS</h2> <h3>add</h3>
<pre>        $query-&gt;add(Plucene::Search::Query $query, $required, $prohibited);
</pre>
<p>Adds a clause to a boolean query. Clauses may be:</p>
<dl> 
<dt>required</dt> 
<dd>which means that documents which <i>do not</i> match this sub-query will <i>not</i> match the boolean query;</dd> 
<dt>prohibited</dt> 
<dd>which means that documents which <i>do</i> match this sub-query will <i>not</i> match the boolean query; or</dd> 
 
<dd>neither, in which case matched documents are neither prohibited from nor required to match the sub-query.</dd>
</dl>
<p>It is an error to specify a clause as both required and prohibited.</p> <h3>add_clause</h3>
<pre>        $self-&gt;add_clause(Plucene::Search::BooleanClause $c);
</pre>
<p>Adds an already-formed clause onto the query.</p> <h3>clauses</h3>
<pre>        my @clauses = $query-&gt;clauses;
</pre> <h3>sum_squared_weights</h3>
<pre>        my $sum_sq_weights = $query-&gt;sum_squared_weights($searcher);
</pre> <h3>normalize</h3>
<pre>        $query-&gt;normalize($norm);
</pre> <h3>to_string</h3>
<pre>        my $as_string = $query-&gt;to_string($field);
</pre> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 83:</dt> 
<dd>Expected text after =item, not a bullet</dd>
</dl>
