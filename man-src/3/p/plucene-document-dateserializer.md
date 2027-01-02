---
title: "Plucene::Document::DateSerializer(3)"
name: "plucene-document-dateserializer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-document-dateserializer/"
description: "Plucene::Document::DateSerializer – Utility functions for dealing with dates"
---

<p>Plucene::Document::DateSerializer – Utility functions for dealing with dates</p> <h2>SYNOPSIS</h2>
<pre><code>        use Plucene::Document::DateSerializer
        my $field = Plucene::Document::Field-&gt;Text(
                date =&gt; freeze_date(Time::Piece $t)
        );
        $doc-&gt;add($field);</code></pre><h2>DESCRIPTION</h2>
<p>Dates and times in Plucene should be serialized using the &quot;freeze_date&quot; function so that the Plucene::Search::DateFilter can filter on them during future searches.</p> <h2>SUBROUTINES</h2> <h3>freeze_date</h3>
<pre>        my $string = freeze_date(Time::Piece $t)
</pre>
<p>This routine, exported by default, turns a &quot;Time::Piece&quot; object into a string in a format expected by both Plucene and Lucene.</p> <h3>thaw_date</h3>
<pre>        my Time::Piece $t = Plucene::Document::DateSerializer::thaw_date($string)
</pre>
<p>This routine is not exported, and is not used by the Plucene core. It is useful for debugging dates, and simply reverses the &quot;freeze_date&quot; operation.</p>
