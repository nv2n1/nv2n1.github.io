---
title: "Plucene::Search::DateFilter(3)"
name: "plucene-search-datefilter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-datefilter/"
description: "Plucene::Search::DateFilter – Restrict searches to given time periods"
---

<p>Plucene::Search::DateFilter – Restrict searches to given time periods</p> <h2>SYNOPSIS</h2>
<pre><code>        my $filter = Plucene::Search::DateFilter-&gt;new({
                field =&gt; "date",
                from  =&gt; Time::Piece $from,
                to    =&gt; Time::Piece $to
        })
        my $hits = $searcher-&gt;search($query, $filter);</code></pre><h2>DESCRIPTION</h2>
<p>This class can restrict the results of a search to a set of dates. This requires a field to have been indexed using Plucene::Document::DateSerializer. See the documentation for that module for how to do this.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $filter = Plucene::Search::DateFilter-&gt;new({
                field =&gt; &quot;date&quot;,
                from  =&gt; Time::Piece $from,
                to    =&gt; Time::Piece $to
        })
</pre>
<p>This creates a new filter. Either of &quot;from&quot; or &quot;to&quot; are optional.</p> <h3>bits</h3>
<p>This is used by the searcher to iterate over the documents and return a bitfield specifying which documents are included in the range.</p>
