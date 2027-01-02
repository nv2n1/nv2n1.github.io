---
title: "KinoSearch1::Search::PhraseQuery(3)"
name: "kinosearch1-search-phrasequery"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-phrasequery/"
description: "KinoSearch1::Search::PhraseQuery – match ordered list of Terms"
---

<p>KinoSearch1::Search::PhraseQuery – match ordered list of Terms</p> <h2>SYNOPSIS</h2>
<pre><code>    my $phrase_query = KinoSearch1::Search::PhraseQuery-&gt;new;
    for ( qw( the who ) ) {
        my $term = KinoSearch1::Index::Term( 'bodytext', $_ );
        $phrase_query-&gt;add_term($term);
    }
    my $hits = $searcher-&gt;search( query =&gt; $phrase_query );</code></pre><h2>DESCRIPTION</h2>
<p>PhraseQuery is a subclass of KinoSearch1::Search::Query for matching against ordered collections of terms.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $phrase_query = KinoSearch1::Search::PhraseQuery-&gt;new;
</pre>
<p>Constructor. Takes no arguments.</p> <h3>add_term</h3>
<pre>    $phrase_query-&gt;add_term($term);
</pre>
<p>Append a term to the phrase to be matched. Takes one argument, a KinoSearch1::Index::Term object.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
