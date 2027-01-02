---
title: "KinoSearch1::Index::Term(3)"
name: "kinosearch1-index-term"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-index-term/"
description: "KinoSearch1::Index::Term – string of text associated with a field"
---

<p>KinoSearch1::Index::Term – string of text associated with a field</p> <h2>SYNOPSIS</h2>
<pre><code>    my $foo_term   = KinoSearch1::Index::Term-&gt;new( 'content', 'foo' );
    my $term_query = KinoSearch1::Search::TermQuery-&gt;new( term =&gt; $foo_term );</code></pre><h2>DESCRIPTION</h2>
<p>The Term is the unit of search. It has two characteristics: a field name, and term text.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $term = KinoSearch1::Index::Term-&gt;new( FIELD_NAME, TERM_TEXT );
</pre>
<p>Constructor.</p> <h3>set_text get_text set_field get_field</h3>
<p>Getters and setters.</p> <h3>to_string</h3>
<p>Returns a string representation of the Term object.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
