---
title: "Search::Xapian::Enquire(3)"
name: "search-xapian-enquire"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-enquire/"
description: "Search::Xapian::Enquire – Make queries against a database"
---

<p>Search::Xapian::Enquire – Make queries against a database</p> <h2>DESCRIPTION</h2>
<p>This class provides an interface to the information retrieval system for the purpose of searching.</p> <h2>METHODS</h2>
<dl> 
<dt>new</dt> 
 
<dt>set_query</dt> 
<dd>takes either a ready made Search::Xapian::Query or a scalar containing a query, which in that case will be passed to Search::Xapian::Query's constructor, together with any other passed arguments.</dd> 
<dt>set_query_object &lt;query&gt;</dt> 
 
<dt>get_query</dt> 
 
<dt>matches &lt;start&gt; &lt;size&gt; [&lt;check_at_least&gt;]</dt> 
<dd>Takes the start element, and maximum number of elements (and optionally the minimum number of matches to check), and returns an array tied to Search::Xapian::MSet::Tied.</dd> 
<dt>get_matching_terms_begin</dt> 
<dd>Returns a Search::Xapian::TermIterator, pointing to the start of the stream.</dd> 
<dt>get_matching_terms_end</dt> 
<dd>Returns a Search::Xapian::TermIterator, pointing to the end of the stream.</dd> 
<dt>set_collapse_key &lt;collapse_key&gt;</dt> 
 
<dt>set_docid_order &lt;order&gt;</dt> 
<dd>Set the direction in which documents are ordered by document id in the returned MSet. <p>This order only has an effect on documents which would otherwise have equal rank. For a weighted probabilistic match with no sort value, this means documents with equal weight. For a boolean match, with no sort value, this means all documents. And if a sort value is used, this means documents with equal sort value (and also equal weight if ordering on relevance after the sort).</p> <p>order can be ENQ_ASCENDING (the default, docids sort in ascending order), ENQ_DESCENDING (docds sort in descending order), or ENQ_DONT_CARE (docids sort in whatever order is most efficient for the backend.)</p> <p>Note: If you add documents in strict date order, then a boolean search - i.e. set_weighting_scheme(Search::Xapian::BoolWeight-&gt;<b>new()</b>) - with set_docid_order(ENQ_DESCENDING) is a very efficient way to perform &quot;sort by date, newest first&quot;.</p> </dd> 
<dt>set_cutoff &lt;percent_cutoff&gt; [&lt;weight_cutoff&gt;]</dt> 
 
<dt>set_sort_by_relevance</dt> 
<dd>Set the sorting to be by relevance only. This is the default.</dd> 
<dt>set_sort_by_value &lt;sort_key&gt; [&lt;ascending&gt;]</dt> 
<dd>Set the sorting to be by value only. <p>sort_key - value number to reorder on. Sorting is with a string compare. If ascending is true (the default) higher is better; if ascending is false, lower is better.</p> <p>ascending - If true, document values which sort higher by string compare are better. If false, the sort order is reversed. (default true)</p> </dd> 
<dt>set_sort_by_value_then_relevance &lt;sort_key&gt; [&lt;ascending&gt;]</dt> 
<dd>Set the sorting to be by value, then by relevance for documents with the same value. <p>sort_key - value number to reorder on. Sorting is with a string compare. If ascending is true (the default) higher is better; if ascending is false, lower is better.</p> <p>ascending - If true, document values which sort higher by string compare are better. If false, the sort order is reversed. (default true)</p> </dd> 
<dt>set_sort_by_relevance_then_value &lt;sort_key&gt; [&lt;ascending&gt;]</dt> 
<dd>Set the sorting to be by relevance then value. <p>Note that with the default BM25 weighting scheme parameters, non-identical documents will rarely have the same weight, so this setting will give very similar results to <b>set_sort_by_relevance()</b>. It becomes more useful with particular BM25 parameter settings (e.g. BM25Weight(1,0,1,0,0)) or custom weighting schemes.</p> <p>sort_key - value number to reorder on. Sorting is with a string compare. If ascending is true (the default) higher is better; if ascending is false, lower is better.</p> <p>ascending - If true, document values which sort higher by string compare are better. If false, the sort order is reversed. (default true)</p> </dd> 
<dt>set_sort_by_key &lt;sorter&gt; [&lt;ascending&gt;]</dt> 
<dd>Set the sorting to be by key only. <p>sorter - the functor to use to build the key.</p> <p>ascending - If true, keys which sort higher by string compare are better. If false, the sort order is reversed. (default true)</p> </dd> 
<dt>set_sort_by_key_then_relevance &lt;sorter&gt; [&lt;ascending&gt;]</dt> 
<dd>Set the sorting to be by key, then by relevance for documents with the same key. <p>sorter - the functor to use to build the key.</p> <p>ascending - If true, keys which sort higher by string compare are better. If false, the sort order is reversed. (default true)</p> </dd> 
<dt>set_sort_by_relevance_then_key &lt;sorter&gt; [&lt;ascending&gt;]</dt> 
<dd>Set the sorting to be by relevance then key. <p>sorter - the functor to use to build the key.</p> <p>ascending - If true, keys which sort higher by string compare are better. If false, the sort order is reversed. (default true)</p> </dd> 
<dt>get_mset</dt> 
<dd>Get match set.</dd> 
<dt>get_eset &lt;maxitems&gt; &lt;rset&gt; [&lt;decider&gt;]</dt> 
<dd>Get set of query expansion terms.</dd> 
<dt>get_description</dt> 
<dd>Return a description of this object.</dd> 
<dt>add_matchspy &lt;spy&gt;</dt> 
<dd>Add a matchspy. <p>This matchspy will be called with some of the documents which match the query, during the match process.</p> </dd> 
<dt>clear_matchspies</dt> 
<dd>Remove all the matchspies.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian::Query, Search::Xapian::Database, Search::Xapian::MatchSpy</p>
