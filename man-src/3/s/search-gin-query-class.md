---
title: "Search::GIN::Query::Class(3)"
name: "search-gin-query-class"
section: "3"
letter: "s"
url: "/docs/linux/man/3-search-gin-query-class/"
description: "Search::GIN::Query::Class – Create class-based GIN queries"
---

<p>Search::GIN::Query::Class – Create class-based GIN queries</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    use Search::GIN::Query::Class;
    my $query = Search::GIN::Query::Class-&gt;new(
        class =&gt; 'Person',
    );</code></pre><h2>DESCRIPTION</h2>
<p>Creates a class-based GIN query that can be used to search records in a storage.</p>
<p>This is a ready-to-use query that uses class definitions (specifically &quot;class&quot;, &quot;does&quot; and &quot;blessed&quot;) to search through the storage.</p> <h2>METHODS/SUBROUTINES</h2> <h3>new</h3>
<p>Creates a new query.</p> <h2>ATTRIBUTES</h2> <h3>class</h3>
<p>The class of the object you want to find.</p>

<pre>    my $query = Search::GIN::Query::Class-&gt;new(
        class =&gt; 'Person',
    );
</pre> <h3>does</h3>
<p>A role consumed by the object you want to find.</p>

<pre>    my $query = Search::GIN::Query::Class-&gt;new(
        does =&gt; 'TheMonkey',
    );
</pre> <h3>blessed</h3>
<p>The name of the package that the object is blessed into.</p>

<pre>    my $query = Search::GIN::Query::Class-&gt;new(
        blessed =&gt; 'Person',
    );
</pre> <h2>AUTHOR</h2>
<p>XXXX XXX'XX (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2008 by XXXX XXX'XX (Yuval Kogman), Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
