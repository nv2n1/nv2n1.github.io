---
title: "Search::Xapian::Stem(3)"
name: "search-xapian-stem"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-xapian-stem/"
description: "Search::Xapian::Stem – Snowball stemmer"
---

<p>Search::Xapian::Stem – Snowball stemmer</p> <h2>SYNOPSIS</h2>
<pre><code>    my $stemmer = Search::Xapian::Stem-&gt;new('norwegian');
    my $stemmed_foo = $stemmer-&gt;stem_word($foo);</code></pre> <h2>METHODS</h2>
<dl> 
<dt>new &lt;language&gt;</dt> 
<dd>Constructor. Takes the language to stem as a parameter.</dd> 
<dt>stem_word &lt;word&gt;</dt> 
<dd>Returns the stemmed form of the given word.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Search::Xapian, Search::Xapian::QueryParser, Search::Xapian::TermGenerator</p>
