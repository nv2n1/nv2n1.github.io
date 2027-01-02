---
title: "MongoDB::BulkWriteView(3)"
name: "mongodb-bulkwriteview"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-bulkwriteview/"
description: "MongoDB::BulkWriteView – Bulk write operations against a query document"
---

<p>MongoDB::BulkWriteView – Bulk write operations against a query document</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    my $bulk = $collection-&gt;initialize_ordered_bulk_op;
    # Update one document matching the selector
    bulk-&gt;find( { a =&gt; 1 } )-&gt;update_one( { '$inc' =&gt; { x =&gt; 1 } } );
    # Update all documents matching the selector
    bulk-&gt;find( { a =&gt; 2 } )-&gt;update_many( { '$inc' =&gt; { x =&gt; 2 } } );
    # Update all documents matching the selector, with respect to a collation
    bulk-&gt;find( { a =&gt; { '$gte' =&gt; 'F' } )-&gt;collation($collation)
          -&gt;update_many( { '$inc' =&gt; { x =&gt; 2 } } );
    # Update all documents
    bulk-&gt;find( {} )-&gt;update_many( { '$inc' =&gt; { x =&gt; 2 } } );
    # Replace entire document (update with whole doc replace)
    bulk-&gt;find( { a =&gt; 3 } )-&gt;replace_one( { x =&gt; 3 } );
    # Update one document matching the selector or upsert
    bulk-&gt;find( { a =&gt; 1 } )-&gt;upsert()-&gt;update_one( { '$inc' =&gt; { x =&gt; 1 } } );
    # Update all documents matching the selector or upsert
    bulk-&gt;find( { a =&gt; 2 } )-&gt;upsert()-&gt;update_many( { '$inc' =&gt; { x =&gt; 2 } } );
    # Replaces a single document matching the selector or upsert
    bulk-&gt;find( { a =&gt; 3 } )-&gt;upsert()-&gt;replace_one( { x =&gt; 3 } );
    # Remove a single document matching the selector
    bulk-&gt;find( { a =&gt; 4 } )-&gt;delete_one();
    # Remove all documents matching the selector
    bulk-&gt;find( { a =&gt; 5 } )-&gt;delete_many();
    # Update any arrays with the matching filter
    bulk-&gt;find( {} )-&gt;arrayFilters([ { 'i.b' =&gt; 1 } ])-&gt;update_many( { '$set' =&gt; { 'y.$[i].b' =&gt; 2 } } );
    # Remove all documents matching the selector, with respect to a collation
    bulk-&gt;find( { a =&gt; { '$gte' =&gt; 'F' } )-&gt;collation($collation)-&gt;delete_many();
    # Remove all documents
    bulk-&gt;find( {} )-&gt;delete_many();</code></pre><h2>DESCRIPTION</h2>
<p>This class provides means to specify write operations constrained by a query document.</p>
<p>To instantiate a &quot;MongoDB::BulkWriteView&quot;, use the find method from MongoDB::BulkWrite.</p>
<p>Except for &quot;arrayFilters&quot;, &quot;collation&quot; and &quot;upsert&quot;, all methods have an empty return on success; an exception will be thrown on error.</p> <h2>METHODS</h2> <h3>arrayFilters</h3>
<pre>    $bulk-&gt;arrayFilters( $array_filters )-&gt;update_many( $modification );
</pre>
<p>Returns a new &quot;MongoDB::BulkWriteView&quot; object, where the specified arrayFilter will be used to determine which array elements to modify for an update operation on an array field.</p> <h3>collation</h3>
<pre>    $bulk-&gt;collation( $collation )-&gt;delete_one;
</pre>
<p>Returns a new &quot;MongoDB::BulkWriteView&quot; object, where the specified collation will be used to determine which documents match the query document. A collation can be specified for any deletion, replacement, or update.</p> <h3>delete_many</h3>
<pre>    $bulk-&gt;delete_many;
</pre>
<p>Removes all documents matching the query document.</p> <h3>delete_one</h3>
<pre>    $bulk-&gt;delete_one;
</pre>
<p>Removes a single document matching the query document.</p> <h3>replace_one</h3>
<pre>    $bulk-&gt;replace_one( $doc );
</pre>
<p>Replaces the document matching the query document. The document to replace must not have any keys that begin with a dollar sign, &quot;$&quot;.</p> <h3>update_many</h3>
<pre>    $bulk-&gt;update_many( $modification );
</pre>
<p>Updates all documents matching the query document. The modification document must have all its keys begin with a dollar sign, &quot;$&quot;.</p> <h3>update_one</h3>
<pre>    $bulk-&gt;update_one( $modification );
</pre>
<p>Updates a single document matching the query document. The modification document must have all its keys begin with a dollar sign, &quot;$&quot;.</p> <h3>upsert</h3>
<pre>    $bulk-&gt;upsert-&gt;replace_one( $doc );
</pre>
<p>Returns a new &quot;MongoDB::BulkWriteView&quot; object that will treat every update, update_one or replace_one operation as an upsert operation.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
