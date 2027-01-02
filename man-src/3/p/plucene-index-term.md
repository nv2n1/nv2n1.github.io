---
title: "Plucene::Index::Term(3)"
name: "plucene-index-term"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-index-term/"
description: "Plucene::Index::Term – a word from text"
---

<p>Plucene::Index::Term – a word from text</p> <h2>SYNOPSIS</h2>
<pre><code>        my $term = Plucene::Index::Term-&gt;new({
                        field =&gt; $field_name,
                        text  =&gt; $text,
        });
        # with two Plucene::Index::Term objects you can do:
        
        if ($term1-&gt;eq($term2)) { ... }
        # etc</code></pre><h2>DESCRIPTION</h2>
<p>A Term represents a word from text, and is the unit of search. It is composed of two elements, the text of the word, as a string, and the name of the field that the text occured in, as a string.</p>
<p>Note that terms may represent more than words from text fields, but also things like dates, email addresses, urls, etc.</p> <h2>METHODS</h2> <h3>eq / ne / lt / gt / ge / le</h3>
<p>Exactly what you would think they are.</p>
