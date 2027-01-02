---
title: "Search::GIN::Query::Manual(3)"
name: "search-gin-query-manual"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-gin-query-manual/"
description: "Search::GIN::Query::Manual – Create manual GIN queries"
---

<p>Search::GIN::Query::Manual – Create manual GIN queries</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use Search::GIN::Query::Manual;
    my $query = Search::GIN::Query::Manual-&gt;new(
        values =&gt; {
            name =&gt; 'Homer',
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p>Creates a manual GIN query that can be used to search records in a storage.</p>
<p>Unlike the stock GIN queries (Search::GIN::Query::Class, Search::GIN::Query::Attributes), with this object you define your search manually, allowing you to create any search you want.</p> <h2>METHODS/SUBROUTINES</h2> <h3>new</h3>
<p>Creates a new query.</p> <h2>ATTRIBUTES</h2> <h3>values</h3>
<p>The keys and values to build the query for.</p> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by XXXX XXX'XX (Yuval Kogman), Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
