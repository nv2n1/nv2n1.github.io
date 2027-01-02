---
title: "Catmandu::Store::MongoDB::CQL(3)"
name: "catmandu-store-mongodb-cql"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-store-mongodb-cql/"
description: "Catmandu::Store::MongoDB::CQL – Converts a CQL query string to a MongoDB query string"
---

<p>Catmandu::Store::MongoDB::CQL – Converts a CQL query string to a MongoDB query string</p> <h2>SYNOPSIS</h2>
<pre><code>    $mongo_query = Catmandu::Store::ElasticSearch::CQL
                    -&gt;new(mapping =&gt; $cql_mapping)
                    -&gt;parse($cql_query_string);</code></pre><h2>DESCRIPTION</h2>
<p>This package currently parses most of CQL 1.1:</p>

<pre>    and
    or
    not
    srw.allRecords
    srw.serverChoice
    srw.anywhere
    cql.allRecords
    cql.serverChoice
    cql.anywhere
    =
    scr
    &lt;
    &gt;
    &lt;=
    &gt;=
    &lt;&gt;
    exact
    all
    any
    within
</pre>
<p>See &lt;https://www.loc.gov/standards/sru/cql/spec.html&gt; for more information on the CQL query language.</p> <h2>LIMITATIONS</h2>
<p>MongoDB is not a full-text search engine. All queries will try to find exact matches in the database, except for the 'any' and 'all' relations which will translate queries into wildcard queries (which are slow!):</p>

<pre>   title any 'funny cats'
</pre>
<p>will be treated internally as something like:</p>

<pre>    title : { $regex : /funny/ } OR title : { $regex : /cats/ }
</pre>
<p>And,</p>

<pre>    title all 'funny cats'
</pre>
<p>as</p>

<pre>    title : { $regex : /funny/ } AND title : { $regex : /cats/ }
</pre>
<p>This makes the 'any' and 'all' not as efficient (fast) as exact matches '==','exact'.</p> <h2>METHODS</h2> <h3>parse</h3>
<p>Parses the given CQL query string with CQL::Parser and converts it to a Mongo query string.</p> <h3>visit</h3>
<p>Converts the given CQL::Node to a Mongo query string.</p> <h2>REMARKS</h2>
<p>no support for fuzzy search, search modifiers, sortBy and encloses</p> <h2>SEE ALSO</h2>
<p>CQL::Parser.</p>
