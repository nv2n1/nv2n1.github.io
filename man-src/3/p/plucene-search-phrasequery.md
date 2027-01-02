---
title: "Plucene::Search::PhraseQuery(3)"
name: "plucene-search-phrasequery"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-phrasequery/"
description: "Plucene::Search::PhraseQuery – A query that matchs a phrase"
---

<p>Plucene::Search::PhraseQuery – A query that matchs a phrase</p> <h2>SYNOPSIS</h2>
<pre><code>        # isa Plucene::Search::Query</code></pre><h2>DESCRIPTION</h2>
<p>A Query that matches documents containing a particular sequence of terms.</p>
<p>A phrase query represents a query that is matched against a consecutive sequence of terms in the field. For example, the phrase query 'winding road' should match 'winding road' but not 'road winding' (with the exception of more relaxed slop factors).</p>
<p>Phrase queries are represented in Plucene's API by instances of the PharseQuery class. These instances contain an ordered list of Term objects that represent the terms to match. For obvious reasons, all terms in a PhraseQuery must refer to the same field.</p>
<p>A phrase query may have an optional boost factor and an optional slop parameter (default = 0). The slop parameter can be used to relax the phrase matching by accepting somewhat out of order sequences of the terms.</p> <h2>METHODS</h2> <h3>add</h3>
<p>Adds a term to the end of the query phrase.</p> <h3>sum_squared_weights</h3>
<p>The sum squared weights of this query.</p> <h3>normalize</h3>
<p>Normalize the query.</p> <h3>to_string</h3>
<p>Prints a user-readable version of this query.</p>
