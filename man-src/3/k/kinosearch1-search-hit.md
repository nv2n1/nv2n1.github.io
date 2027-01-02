---
title: "KinoSearch1::Search::Hit(3)"
name: "kinosearch1-search-hit"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-search-hit/"
description: "KinoSearch1::Search::Hit – successful match against a Query"
---

<p>KinoSearch1::Search::Hit – successful match against a Query</p> <h2>DESCRIPTION</h2>
<p>A Hit object is a storage vessel which holds a Doc, a floating point score, and an integer document id.</p> <h2>METHODS</h2> <h3>get_doc</h3>
<pre>    my $doc = $hit-&gt;get_doc;
</pre>
<p>Return the Hit's KinoSearch1::Document::Doc object.</p> <h3>get_score</h3>
<pre>    my $score = $hit-&gt;get_score;
</pre>
<p>Return the Hit's score.</p> <h3>get_id</h3>
<pre>    my $doc_number = $hit-&gt;get_id;
</pre>
<p>Return the Hit's document number. Note that this document number is not permanent, and will likely become invalid the next time the index is updated.</p> <h3>get_field_values</h3>
<pre>    my $hashref = $hit-&gt;get_field_values;
</pre>
<p>Return the values of the Hit's constituent fields as a hashref.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
