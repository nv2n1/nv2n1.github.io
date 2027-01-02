---
title: "Catmandu::Store::Solr::CQL(3)"
name: "catmandu-store-solr-cql"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-solr-cql/"
description: "Catmandu::Store::Solr::CQL – Converts a CQL query string to a Solr query string"
---

<p>Catmandu::Store::Solr::CQL – Converts a CQL query string to a Solr query string</p> <h2>SYNOPSIS</h2>
<pre><code>    $solr_query_string = Catmandu::Store::Solr::CQL-&gt;parse($cql_query_string);</code></pre><h2>DESCRIPTION</h2>
<p>This package currently parses most of CQL 1.1:</p>

<pre>    and
    or
    not
    prox
    prox/distance&lt;$n
    srw.allRecords
    srw.serverChoice
    srw.anywhere
    cql.allRecords
    cql.serverChoice
    cql.anywhere
    =
    scr
    =/fuzzy
    scr/fuzzy
    &lt;
    &gt;
    &lt;=
    &gt;=
    &lt;&gt;
    exact
    all
    any
    within
</pre> <h2>METHODS</h2> <h3>parse</h3>
<p>Parses the given CQL query string with CQL::Parser and converts it to a Solr query string.</p> <h3>visit</h3>
<p>Converts the given CQL::Node to a Solr query string.</p> <h2>TODO</h2>
<p>support cql 1.2, more modifiers (esp. masked), sortBy, encloses</p> <h2>SEE ALSO</h2>
<p>CQL::Parser.</p>
