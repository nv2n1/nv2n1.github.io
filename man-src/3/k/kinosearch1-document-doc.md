---
title: "KinoSearch1::Document::Doc(3)"
name: "kinosearch1-document-doc"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kinosearch1-document-doc/"
description: "KinoSearch1::Document::Doc – a document"
---

<p>KinoSearch1::Document::Doc – a document</p> <h2>SYNOPSIS</h2>
<pre><code>    my $doc = $invindexer-&gt;new_doc;
    $doc-&gt;set_value( title    =&gt; $title );
    $doc-&gt;set_value( bodytext =&gt; $bodytext );
    $invindexer-&gt;add($doc);</code></pre><h2>DESCRIPTION</h2>
<p>A Doc object is akin to a row in a database, in that it is made up of several fields, each of which has a value.</p>
<p>Doc objects are only created via factory methods of other classes.</p> <h2>METHODS</h2> <h3>set_value get_value</h3>
<pre>    $doc-&gt;set_value( title =&gt; $title_text );
    my $text = $doc-&gt;get_value( 'title' );
</pre>
<p>&quot;set_value&quot; and &quot;get_value&quot; are used to modify and access the values of the fields within a Doc object.</p> <h3>set_boost get_boost</h3>
<pre>    $doc-&gt;set_boost(2.5);
</pre>
<p>&quot;boost&quot; is a scoring multiplier. Setting boost to something other than 1 causes a document to score better or worse against a given query relative to other documents.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 Marvin Humphrey</p> <h2>LICENSE, DISCLAIMER, BUGS, etc.</h2>
<p>See KinoSearch1 version 1.01.</p>
