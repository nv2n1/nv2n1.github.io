---
title: "Plucene::Search::Hits(3)"
name: "plucene-search-hits"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-hits/"
description: "Plucene::Search::Hits – A list of ranked documents"
---

<p>Plucene::Search::Hits – A list of ranked documents</p> <h2>SYNOPSIS</h2>
<pre><code>        my $hits = Plucene::Search::Hits-&gt;new;
        my     $doc = $hits-&gt;doc($n);
        my   $score = $hits-&gt;score($n);
        my $hit_doc = $hits-&gt;hit_doc($n);</code></pre><h2>DESCRIPTION</h2>
<p>This is a list of ranked documents, used to hold search results.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $hits = Plucene::Search::Hits-&gt;new;
</pre> <h3>query / searcher / filter / length / hit_docs / first / last / num_docs / max_docs</h3>
<p>Get / set these attributes.</p> <h3>doc</h3>
<pre>        my $doc = $hits-&gt;doc($n);
</pre>
<p>Returns the nth document.</p> <h3>score</h3>
<pre>        my $score = $hits-&gt;score($n);
</pre>
<p>The score of the nth document.</p> <h3>hit_doc</h3>
<pre>        my $hit_doc = $hits-&gt;hit_doc($n);
</pre>
<p>Returns the nth hit document.</p>
