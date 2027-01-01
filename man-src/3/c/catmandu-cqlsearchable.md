---
title: "Catmandu::CQLSearchable(3)"
name: "catmandu-cqlsearchable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-cqlsearchable/"
description: "Catmandu::CQLSearchable – Optional role for CQL searchable stores"
---

<p>Catmandu::CQLSearchable – Optional role for CQL searchable stores</p> <h2>SYNOPSIS</h2>
<pre><code>    my $hits  = $store-&gt;bag-&gt;search(
           cql_query =&gt; 'keyword any dna',
           sru_sortkeys  =&gt; 'title,,0',
           limit =&gt; 100,
    );</code></pre><h2>METHODS</h2> <h3>search(cql_query =&gt; $cql, sru_sortkeys =&gt; $sort, ...)</h3>
<p>This method behaves exactly like the &quot;search&quot; method in Catmandu::Searchable but with extra &quot;cql_query&quot; and &quot;sru_sortkeys&quot; arguments.</p> <h3>searcher(cql_query =&gt; $cql, sru_sortkeys =&gt; $sort, ...)</h3>
<p>This method behaves exactly like the &quot;searcher&quot; method in Catmandu::Searchable but with extra &quot;cql_query&quot; and &quot;sru_sortkeys&quot; arguments.</p> <h3>delete_by_query(cql_query =&gt; $cql, ...)</h3>
<p>This method behaves exactly like the &quot;delete_by_query&quot; method in Catmandu::Searchable but with an extra &quot;cql_query&quot; argument.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Searchable</p>
