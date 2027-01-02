---
title: "Plucene::Search::Searcher(3)"
name: "plucene-search-searcher"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-searcher/"
description: "Plucene::Search::Searcher – base class for searchers"
---

<p>Plucene::Search::Searcher – base class for searchers</p> <h2>DESCRIPTION</h2>
<p>Abstract base class for searchers.</p>
<p>Searching is the operation of locating a subset of the documents that contains desired content or that their attributes match some specification.</p>
<p>The input for a search operation is a 'query' that specifies a criteria for selecting the documents and its output is a list of documents ('hits') that matched that criteria.</p>
<p>The hit list is typically ordered by some measure of relevancy (called 'ranking' or 'scoring') and may contain only a subset of the set of documents that matched the query (typically the ones with the highest scored documents).</p>
<p>The search operation is performed on an 'index' which is a specialized database that contains a pre compiled information of the document set. The index database is optimized for locating quickly documents that contains certain words or terms.</p> <h2>METHODS</h2> <h3>doc_freq / max_doc / doc / _search_hc search_top</h3>
<p>These must be defined in a subclas</p> <h3>search</h3>
<pre>        my Plucene::Search::Hits $hits = $searcher-&gt;new($query, $filter);
</pre>
<p>This will return the Plucene::Search::Hits object for the passed in query and filter. At this stage, filter is optional.</p> <h3>search_hc</h3>
