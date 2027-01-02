---
title: "Search::GIN::Query::Attributes(3)"
name: "search-gin-query-attributes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-gin-query-attributes/"
description: "Search::GIN::Query::Attributes – Create attributes-based GIN queries"
---

<p>Search::GIN::Query::Attributes – Create attributes-based GIN queries</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use Search::GIN::Query::Attributes;
    my $query = Search::GIN::Query::Attributes-&gt;new(
        attributes =&gt; {
            name =&gt; 'Homer',
        },
    );</code></pre><h2>DESCRIPTION</h2>
<p>Creates an attributes-based GIN query that can be used to search records in a storage.</p>
<p>This is a ready-to-use query that uses an object's attributes to search through the storage.</p> <h2>METHODS/SUBROUTINES</h2> <h3>new</h3>
<p>Creates a new query.</p> <h2>ATTRIBUTES</h2> <h3>attributes</h3>
<p>Attributes of the object you want to find.</p>

<pre>    my $query = Search::GIN::Query::Attributes-&gt;new(
        attributes =&gt; {
            name =&gt; 'Homer',
            city =&gt; 'Springfield',
        },
    );
</pre> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by XXXX XXX'XX (Yuval Kogman), Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
