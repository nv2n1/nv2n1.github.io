---
title: "Plucene::Search::PhrasePositions(3)"
name: "plucene-search-phrasepositions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-search-phrasepositions/"
description: "Plucene::Search::PhrasePositions – The position of a phrase"
---

<p>Plucene::Search::PhrasePositions – The position of a phrase</p> <h2>SYNOPSIS</h2>
<pre><code>        my $phpos = Plucene::Search::PhrasePositions-&gt;new;
        my      $next = $phpos-&gt;next;
        my $first_pos = $phpos-&gt;first_position;
        my  $next_pos = $phpos-&gt;next_position;</code></pre> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $phpos = Plucene::Search::PhrasePositions-&gt;new;
</pre>
<p>Make a new Plucene::Search::PhrasePositions object.</p> <h3>doc / position / count / offset / tp / next</h3>
<p>Get / set these attibutes.</p> <h3>next</h3>
<pre>        my $next = $phpos-&gt;next;
</pre> <h3>first_position</h3>
<pre>        my $first = $phpos-&gt;first_position;
</pre> <h3>next_position</h3>
<pre>        my $next_pos = $phpos-&gt;next_position;
</pre>
