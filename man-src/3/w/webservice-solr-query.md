---
title: "WebService::Solr::Query(3)"
name: "webservice-solr-query"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-solr-query/"
description: "WebService::Solr::Query – Abstract query syntax for Solr queries"
---

<p>WebService::Solr::Query – Abstract query syntax for Solr queries</p> <h2>SYNOPSIS</h2>
<pre><code>    my $query  = WebService::Solr::Query-&gt;new( { foo =&gt; 'bar' } );
    my $result = $solr-&gt;search( $query );</code></pre><h2>DESCRIPTION</h2>
<p>WebService::Solr::Query provides a programmatic way to generate queries to be sent to Solr. Syntax wise, it attempts to be as close to SQL::Abstract WHERE clauses as possible, with obvious exceptions for idioms that do not exist in SQL. Just as values in SQL::Abstract are SQL-escaped, this module does the appropriate Solr-escaping on all values passed to the object (see &quot;escape()&quot;).</p> <h2>QUERY SYNTAX</h2> <h3>Key-Value Pairs</h3>
<p>The simplest way to search is with key value pairs.</p>

<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; 'bar' } );
    # RESULT: (foo:&quot;bar&quot;)
</pre> <h3>Implicit AND and OR</h3>
<p>By default, data received as a HASHREF is AND'ed together.</p>

<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; 'bar', baz =&gt; 'quux' } );
    # RESULT: (foo:&quot;bar&quot; AND baz:&quot;quux&quot;)
</pre>
<p>Furthermore, data received as an ARRAYREF is OR'ed together.</p>

<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; [ 'bar', 'baz' ] } );
    # RESULT: (foo:&quot;bar&quot; OR foo:&quot;baz&quot;)
</pre> <h3>Nested AND and OR</h3>
<p>The ability to nest AND and OR boolean operators is essential to express complex queries. The &quot;-and&quot; and &quot;-or&quot; prefixes have been provided for this need.</p>

<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; [
        -and =&gt; { -prohibit =&gt; 'bar' }, { -require =&gt; 'baz' }
    ] } );
    # RESULT: (((-foo:&quot;bar&quot;) AND (+foo:&quot;baz&quot;)))
    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; [
        -or =&gt; { -require =&gt; 'bar' }, { -prohibit =&gt; 'baz' }
    ] } );
    # RESULT: (((+foo:&quot;bar&quot;) OR (-foo:&quot;baz&quot;)))
</pre> <h3>Default Field</h3>
<p>To search the default field, use the &quot;-default&quot; prefix.</p>

<pre>    my $q = WebService::Solr::Query-&gt;new( { -default =&gt; 'bar' } );
    # RESULT: (&quot;bar&quot;)
</pre> <h3>Require/Prohibit</h3>
<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; { -require =&gt; 'bar' } } );
    # RESULT: (+foo:&quot;bar&quot;)
    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; { -prohibit =&gt; 'bar' } } );
    # RESULT: (-foo:&quot;bar&quot;)
</pre> <h3>Range</h3>
<p>There are two types of range queries, inclusive (&quot;-range_inc&quot;) and exclusive (&quot;-range_exc&quot;). The &quot;-range&quot; prefix can be used in place of &quot;-range_inc&quot;.</p>

<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; { -range =&gt; ['a', 'z'] } } );
    # RESULT: (+foo:[a TO z])
    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; { -range_exc =&gt; ['a', 'z'] } } );
    # RESULT: (+foo:{a TO z})
</pre> <h3>Boost</h3>
<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; { -boost =&gt; [ 'bar', '2.0' ] } } );
    # RESULT: (foo:&quot;bar&quot;^2.0)
</pre> <h3>Proximity</h3>
<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; { -proximity =&gt; [ 'bar baz', 10 ] } } );
    # RESULT: (foo:&quot;bar baz&quot;~10)
</pre> <h3>Fuzzy</h3>
<pre>    my $q = WebService::Solr::Query-&gt;new( { foo =&gt; { -fuzzy =&gt; [ 'bar', '0.8' ] } } );
    # RESULT: (foo:bar~0.8)
</pre> <h3>Literal Queries</h3>
<p>Specifying a scalar ref as a value in a key-value pair will allow arbitrary queries to be sent across the line. <b>NB:</b> This will bypass any data massaging done on regular strings, thus the onus of properly escaping the data is left to the user.</p>

<pre>    my $q = WebService::Solr::Query-&gt;new( { '*' =&gt; \'*' } )
    # RESULT (*:*)
</pre> <h2>ACCESSORS</h2>
<dl> 
<dt>•</dt> 
<dd>query - stores the original query structure</dd>
</dl> <h2>METHODS</h2> <h3>new( \%query )</h3>
<p>Creates a new query object with the given hashref.</p> <h3>stringify( )</h3>
<p>Converts the supplied structure into a Solr/Lucene query.</p> <h3>escape( $value )</h3>
<p>The following values must be escaped in a search value:</p>

<pre>    + - &amp; | ! ( ) { } [ ] ^ &quot; ~ * ? : \
</pre>
<p><b>NB:</b> Values sent to &quot;new()&quot; are automatically escaped for you.</p> <h3>unescape( $value )</h3>
<p>Unescapes values escaped in &quot;escape()&quot;.</p> <h3>D</h3>
<p>Debugging constant, default: off.</p> <h3>BUILDARGS</h3>
<p>Moo method to handle input to &quot;new()&quot;.</p> <h2>SEE ALSO</h2>
<ul> <li>WebService::Solr</li> <li>http://wiki.apache.org/solr/SolrQuerySyntax</li>
</ul> <h2>AUTHORS</h2>
<p>Andy Lester &quot;andy@petdance.com&quot;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Jos Boumans &lt;kane@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2014 National Adult Literacy Database Copyright 2015-2020 Andy Lester</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
