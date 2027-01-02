---
title: "KinoSearch1::Search::Hits(3)"
name: "kinosearch1-search-hits"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-hits/"
description: "KinoSearch1::Search::Hits – access search results"
---

<p>KinoSearch1::Search::Hits – access search results</p> <h2>SYNOPSIS</h2>
<pre><code>    my $hits = $searcher-&gt;search( query =&gt; $query );
    $hits-&gt;seek( 0, 10 );
    while ( my $hashref = $hits-&gt;fetch_hit_hashref ) {
        print "&lt;p&gt;$hashref-&gt;{title} &lt;em&gt;$hashref-&gt;{score}&lt;/em&gt;&lt;/p&gt;\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Hits objects are used to access the results of a search. By default, a hits object provides access to the top 100 matches; the <b>seek()</b> method provides finer-grained control.</p>
<p>A classic application would be paging through hits. The first time, seek to a START of 0, and retrieve 10 documents. If the user wants to see more -- and there are more than 10 total hits -- seek to a START of 10, and retrieve 10 more documents. And so on.</p> <h2>METHODS</h2> <h3>seek</h3>
<pre>    $hits-&gt;seek( START, NUM_TO_RETRIEVE );
</pre>
<p>Position the Hits iterator at START, and capture NUM_TO_RETRIEVE docs.</p> <h3>total_hits</h3>
<pre>    my $num_that_matched = $hits-&gt;total_hits;
</pre>
<p>Return the total number of documents which matched the query used to produce the Hits object. (This number is unlikely to match NUM_TO_RETRIEVE.)</p> <h3>fetch_hit</h3>
<pre>    while ( my $hit = $hits-&gt;fetch_hit ) {
        # ...
    }
</pre>
<p>Return the next hit as a KinoSearch1::Search::Hit object.</p> <h3>fetch_hit_hashref</h3>
<pre>    while ( my $hashref = $hits-&gt;fetch_hit_hashref ) {
        # ...
    }
</pre>
<p>Return the next hit as a hashref, with the field names as keys and the field values as values. An entry for &quot;score&quot; will also be present, as will an entry for &quot;excerpt&quot; if <b>create_excerpts()</b> was called earlier. However, if the document contains stored fields named &quot;score&quot; or &quot;excerpt&quot;, they will not be clobbered.</p> <h3>create_excerpts</h3>
<pre>    my $highlighter = KinoSearch1::Highlight::Highlighter-&gt;new(
        excerpt_field =&gt; 'bodytext',    
    );
    $hits-&gt;create_excerpts( highlighter =&gt; $highlighter );
</pre>
<p>Use the supplied highlighter to generate excerpts. See KinoSearch1::Highlight::Highlighter.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
