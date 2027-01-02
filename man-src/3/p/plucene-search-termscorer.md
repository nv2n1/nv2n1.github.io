---
title: "Plucene::Search::TermScorer(3)"
name: "plucene-search-termscorer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-termscorer/"
description: "Plucene::Search::TermScorer – score terms"
---

<p>Plucene::Search::TermScorer – score terms</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Search::Scorer
        $term_scorer-&gt;score($hc, $end);</code></pre><h2>DESCRIPTION</h2>
<p>This is a Plucene::Search::Scorer subclass for scoring terms.</p> <h2>METHODS</h2> <h3>term_docs / norms / weight / doc / docs / freqs / pointer / pointer_max / score_cache</h3>
<p>Get / set these attributes</p> <h3>score</h3>
<pre>        $term_scorer-&gt;score($hc, $end);
</pre>
