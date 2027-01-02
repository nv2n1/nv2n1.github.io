---
title: "Plucene::Search::BooleanScorer(3)"
name: "plucene-search-booleanscorer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-booleanscorer/"
description: "Plucene::Search::BooleanScorer – A boolean scorer"
---

<p>Plucene::Search::BooleanScorer – A boolean scorer</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Search::Scorer
        $bool_scorer-&gt;add($scorer, $required, $prohibited);
        $bool_scorer-&gt;score($results, $max_doc);</code></pre><h2>DESCRIPTION</h2>
<p>This is a scoring class for boolean scorers.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $bool_scorer = Plucene::Search::BooleanScorer-&gt;new;
</pre>
<p>Create a new Plucene::Search::BooleanScorer object.</p> <h3>next_mask / required_mask / prohibited_mask max_coord / scorers / bucket_table / coord_factors / current_doc</h3>
<p>Get / set these attributes</p> <h3>add</h3>
<pre>        $bool_scorer-&gt;add($scorer, $required, $prohibited);
</pre> <h3>score</h3>
<pre>        $bool_scorer-&gt;score($results, $max_doc);
</pre>
