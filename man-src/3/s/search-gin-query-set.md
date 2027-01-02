---
title: "Search::GIN::Query::Set(3)"
name: "search-gin-query-set"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-gin-query-set/"
description: "Search::GIN::Query::Set – Create queries with set operations"
---

<p>Search::GIN::Query::Set – Create queries with set operations</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    # build a query like:
    # (type:pdf OR type:png) AND (name:Homer OR name:Bart)
    use Search::GIN::Query::Set;
    use Search::GIN::Query::Manual;
    my $query = Search::GIN::Query::Set-&gt;new(
        operation =&gt; 'INTERSECT',
        subqueries =&gt; [
            Search::GIN::Query::Manual-&gt;new(
                values =&gt; {
                   type =&gt; [qw(pdf png)]
                }
            ),
            Search::GIN::Query::Manual-&gt;new(
                values =&gt; {
                   name =&gt; [qw(Homer Bart)]
                }
            ),
        ]
    );</code></pre><h2>DESCRIPTION</h2>
<p>Creates a manual GIN query that can be used to search using basic set theory, in order to build more complex queries.</p>
<p>This query doesn't provide any specific search, it's just a set operator for subqueries. You can build complex queries by using other set queries as subqueries for a set query.</p> <h2>METHODS/SUBROUTINES</h2> <h3>new</h3>
<p>Creates a new query.</p> <h2>ATTRIBUTES</h2> <h3>subqueries</h3>
<p>The subqueries to process</p> <h3>operation</h3>
<p>One of the basic set operators: &quot;UNION&quot;, &quot;INTERSECT&quot; and &quot;EXCEPT&quot;. The default is &quot;UNION&quot;</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by XXXX XXX'XX (Yuval Kogman), Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
