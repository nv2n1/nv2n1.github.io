---
title: "Catmandu::Searchable(3)"
name: "catmandu-searchable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-searchable/"
description: "Catmandu::Searchable – Optional role for searchable stores"
---

<p>Catmandu::Searchable – Optional role for searchable stores</p> <h2>SYNOPSIS</h2>
<pre><code>    my $store = Catmandu::Store::Solr-&gt;new();
    # Return one page of search results (page size = 1000)
    my $hits  = $store-&gt;bag-&gt;search(
           query =&gt; 'dna' ,
           start =&gt; 0 ,
           limit =&gt; 100 ,
           sort  =&gt; 'title desc',
                );
    # Return all the search results as iterator
    my $it    = $store-&gt;bag-&gt;searcher(query =&gt; 'dna');
    $it-&gt;each(sub { ...});
    $store-&gt;bag-&gt;delete_by_query(query =&gt; 'dna');</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>default_limit</dt> 
<dd>The default value for &quot;limit&quot;. By default this is 10.</dd> 
<dt>maximum_limit</dt> 
<dd>The maximum allowed value for &quot;limit&quot;. By default this is 1000.</dd> 
<dt>maximum_offset</dt> 
<dd>The maximum allowed offset. When set no hits will be returned after hit offset is greater than &quot;maximum_offset&quot;, this to avoid deep paging problems. Pagination values will be also be adjusted accordingly.</dd>
</dl> <h2>METHODS</h2> <h3>search(query =&gt; $query, start =&gt; $start, page =&gt; $page, limit =&gt; $num, sort =&gt; $sort)</h3>
<p>Search the database and returns a Catmandu::Hits on success. The Hits represents one result page of at most $num results. The $query and $sort should implement the query and sort syntax of the underlying search engine.</p>
<p>Optionally provide the index of the first result using the &quot;start&quot; option, or the starting page using the &quot;page&quot; option. The number of records in a result page can be set using the &quot;limit&quot; option. Sorting options are being sent verbatim to the underlying search engine.</p> <h3>searcher(query =&gt; $query, start =&gt; $start, limit =&gt; $num, sort =&gt; $sort, cql_query =&gt; $cql)</h3>
<p>Search the database and return a Catmandu::Iterable on success. This iterator can be used to loop over the complete result set. The $query and $sort should implement the query and sort syntax of the underlying search engine.</p>
<p>Optionally provide the index of the first result using the &quot;start&quot; option. The number of records in a page can be set using the &quot;limit&quot; option. Sorting options are being sent verbatim to the underlying search engine.</p> <h3>delete_by_query(query =&gt; $query)</h3>
<p>Delete items from the database that match $query</p> <h2>CQL support</h2>
<p>Stores that are support the CQL query language &lt;https://www.loc.gov/standards/sru/cql/&gt; also accept the &quot;cql_query&quot; and &quot;sru_sortkeys&quot; arguments. See Catmandu::CQLSearchable for more information.</p> <h2>SEE ALSO</h2>
<p>Catmandu::CQLSearchable, Catmandu::Hits, Catmandu::Paged</p>
