---
title: "Plucene::Analysis::StopFilter(3)"
name: "plucene-analysis-stopfilter"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-analysis-stopfilter/"
description: "Plucene::Analysis::StopFilter – the stop filter"
---

<p>Plucene::Analysis::StopFilter – the stop filter</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Analysis::TokenFilter
        my $next = $stop_filter-&gt;next;</code></pre><h2>DESCRIPTION</h2>
<p>This removes stop words from a token stream.</p>
<p>Instances of the StopFilter class are tokens filters that removes from the indexed text words of your choice. Typically this is used to filter out common words ('the', 'a' 'if' etc) that increase the overhead but add no value during searches.</p> <h2>METHODS</h2> <h3>next</h3>
<pre>        my $next = $stop_filter-&gt;next;
</pre>
<p>This returns the next input token whose term is not a stop word.</p>
