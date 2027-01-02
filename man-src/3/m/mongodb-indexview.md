---
title: "MongoDB::IndexView(3)"
name: "mongodb-indexview"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-indexview/"
description: "MongoDB::IndexView – Index management for a collection"
---

<p>MongoDB::IndexView – Index management for a collection</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    my $indexes = $collection-&gt;indexes;
    # listing indexes
    @names = map { $_-&gt;{name} } $indexes-&gt;list-&gt;all;
    my $result = $indexes-&gt;list;
    while ( my $index_doc = $result-&gt;next ) {
        # do stuff with each $index_doc
    }
    # creating indexes
    $name = $indexes-&gt;create_one( [ x =&gt; 1, y =&gt; -1 ], { unique =&gt; 1 } );
    @names = $indexes-&gt;create_many(
        { keys =&gt; [ x =&gt; 1, y =&gt; -1 ], options =&gt; { unique =&gt; 1 } },
        { keys =&gt; [ z =&gt; 1 ] },
    );
    # dropping indexes
    $indexes-&gt;drop_one( "x_1_y_-1" );
    $indexes-&gt;drop_all;</code></pre><h2>DESCRIPTION</h2>
<p>This class models the indexes on a MongoDB::Collection so you can create, list or drop them.</p>
<p>For more on MongoDB indexes, see the MongoDB Manual pages on indexing &lt;http://docs.mongodb.org/manual/core/indexes/&gt;</p> <h2>ATTRIBUTES</h2> <h3>collection</h3>
<p>The MongoDB::Collection for which indexes are being created or viewed.</p> <h2>METHODS</h2> <h3>list</h3>
<pre>    $result = $indexes-&gt;list;
    while ( my $index = $result-&gt;next ) {
        ...
    }
    for my $index ( $result-&gt;all ) {
        ...
    }
</pre>
<p>This method returns a MongoDB::QueryResult which can be used to retrieve index information either one at a time (with &quot;next&quot;) or all at once (with &quot;all&quot;).</p>
<p>If the list can't be retrieved, an exception will be thrown.</p> <h3>create_one</h3>
<pre>    $name = $indexes-&gt;create_one( [ x =&gt; 1 ] );
    $name = $indexes-&gt;create_one( [ x =&gt; 1, y =&gt; 1 ] );
    $name = $indexes-&gt;create_one( [ z =&gt; 1 ], { unique =&gt; 1 } );
</pre>
<p>This method takes an ordered index specification document and an optional hash reference of index options and returns the name of the index created. It will throw an exception on error.</p>
<p>The index specification document is an ordered document (array reference, Tie::IxHash object, or single-key hash reference) with index keys and direction/type.</p>
<p>See &quot;create_many&quot; for important information about index specifications and options.</p>
<p>The following additional options are recognized:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;maxTimeMS&quot; — maximum time in milliseconds before the operation will time out.</dd>
</dl> <h3>create_many</h3>
<pre>    @names = $indexes-&gt;create_many(
        { keys =&gt; [ x =&gt; 1, y =&gt; 1 ] },
        { keys =&gt; [ z =&gt; 1 ], options =&gt; { unique =&gt; 1 } }
    );
    @names = $indexes-&gt;create_many(
        { keys =&gt; [ x =&gt; 1, y =&gt; 1 ] },
        { keys =&gt; [ z =&gt; 1 ], options =&gt; { unique =&gt; 1 } }
        \%global_options,
    );
</pre>
<p>This method takes a list of index models (given as hash references) and returns a list of index names created. It will throw an exception on error.</p>
<p>If the last value is a hash reference without a &quot;keys&quot; entry, it will be assumed to be a set of global options. See below for a list of accepted global options.</p>
<p>Each index module is described by the following fields:</p>
<ul> <li>&quot;keys&quot; (required) — an index specification as an ordered document (array reference, Tie::IxHash object, or single-key hash reference) with index keys and direction/type. See below for more.</li> <li>&quot;options&quot; — an optional hash reference of index options.</li>
</ul>
<p>The &quot;keys&quot; document needs to be ordered. You are <b>STRONGLY</b> encouraged to get in the habit of specifying index keys with an array reference. Because Perl randomizes the order of hash keys, you may <b>ONLY</b> use a hash reference if it contains a single key.</p>
<p>The form of the &quot;keys&quot; document differs based on the type of index (e.g. single-key, multi-key, text, geospatial, etc.).</p>
<p>For single and multi-key indexes, the value is &quot;1&quot; for an ascending index and &quot;-1&quot; for a descending index.</p>

<pre>    [ name =&gt; 1, votes =&gt; -1 ] # ascending on name, descending on votes
</pre>
<p>See Index Types &lt;http://docs.mongodb.org/manual/core/index-types/&gt; in the MongoDB Manual for instructions for other index types.</p>
<p>The &quot;options&quot; hash reference may have a mix of general-purpose and index-type-specific options. See Index Options &lt;http://docs.mongodb.org/manual/reference/method/db.collection.createIndex/#options&gt; in the MongoDB Manual for specifics.</p>
<p>Some of the more commonly used options include:</p>
<ul> <li>&quot;background&quot; — when true, index creation won't block but will run in the background; this is strongly recommended to avoid blocking other operations on the database.</li> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;unique&quot; — enforce uniqueness when true; inserting a duplicate document (or creating one with update modifiers) will raise an error.</li> <li>&quot;name&quot; — a name (string) for the index; one will be generated if this is omitted.</li>
</ul>
<p>Global options specified as the last value can contain the following keys:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;maxTimeMS&quot; — maximum time in milliseconds before the operation will time out.</dd>
</dl> <h3>drop_one</h3>
<pre>    $output = $indexes-&gt;drop_one( $name );
    $output = $indexes-&gt;drop_one( $name, \%options );
</pre>
<p>This method takes the name of an index and drops it. It returns the output of the dropIndexes command (a hash reference) on success or throws a exception if the command errors. However, if the index does not exist, the command output will have the &quot;ok&quot; field as a false value, but no exception will e thrown.</p>
<p>Valid options are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;maxTimeMS&quot; — maximum time in milliseconds before the operation will time out.</dd>
</dl> <h3>drop_all</h3>
<pre>    $output = $indexes-&gt;drop_all;
    $output = $indexes-&gt;drop_all(\%options);
</pre>
<p>This method drops all indexes (except the one on the &quot;_id&quot; field). It returns the output of the dropIndexes command (a hash reference) on success or throws a exception if the command fails.</p>
<p>Valid options are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;maxTimeMS&quot; — maximum time in milliseconds before the operation will time out.</dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
