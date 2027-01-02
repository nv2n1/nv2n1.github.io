---
title: "Plucene::QueryParser(3)"
name: "plucene-queryparser"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-queryparser/"
description: "Plucene::QueryParser – Turn query strings into Plucene::Search::Query objects"
---

<p>Plucene::QueryParser – Turn query strings into Plucene::Search::Query objects</p> <h2>SYNOPSIS</h2>
<pre><code>        my $p = Plucene::QueryParser-&gt;new({
                analyzer =&gt; Plucene::Analysis::Analyzer $a,
                default  =&gt; "text"
        });
        my Plucene::Search::Query $q = $p-&gt;parse("foo bar:baz");</code></pre><h2>DESCRIPTION</h2>
<p>This module is responsible for turning a query string into a Plucene::Query object. It needs to have an Analyzer object to help it tokenize incoming queries, and it also needs to know the default field to be used if no field is given in the query string.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>        my $p = Plucene::QueryParser-&gt;new({
                analyzer =&gt; Plucene::Analysis::Analyzer $a,
                default  =&gt; &quot;text&quot;
        });
</pre>
<p>Construct a new query parser</p> <h3>parse</h3>
<pre>        my Plucene::Search::Query $q = $p-&gt;parse(&quot;foo bar:baz&quot;);
</pre>
<p>Turns the string into a query object.</p>
