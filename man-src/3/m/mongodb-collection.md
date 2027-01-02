---
title: "MongoDB::Collection(3)"
name: "mongodb-collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-collection/"
description: "MongoDB::Collection – A MongoDB Collection"
---

<p>MongoDB::Collection – A MongoDB Collection</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    # get a Collection via the Database object
    $coll = $db-&gt;get_collection("people");
    # insert a document
    $coll-&gt;insert_one( { name =&gt; "John Doe", age =&gt; 42 } );
    # insert one or more documents
    $coll-&gt;insert_many( \@documents );
    # delete a document
    $coll-&gt;delete_one( { name =&gt; "John Doe" } );
    # update a document
    $coll-&gt;update_one( { name =&gt; "John Doe" }, { '$inc' =&gt; { age =&gt; 1 } } );
    # find a single document
    $doc = $coll-&gt;find_one( { name =&gt; "John Doe" } )
    # Get a MongoDB::Cursor for a query
    $cursor = $coll-&gt;find( { age =&gt; 42 } );
    # Cursor iteration
    while ( my $doc = $cursor-&gt;next ) {
        ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class models a MongoDB collection and provides an API for interacting with it.</p>
<p>Generally, you never construct one of these directly with &quot;new&quot;. Instead, you call &quot;get_collection&quot; on a MongoDB::Database object.</p> <h2>USAGE</h2> <h3>Error handling</h3>
<p>Unless otherwise explicitly documented, all methods throw exceptions if an error occurs. The error types are documented in MongoDB::Error.</p>
<p>To catch and handle errors, the Try::Tiny and Safe::Isa modules are recommended:</p>

<pre>    use Try::Tiny;
    use Safe::Isa; # provides $_isa
    try {
        $coll-&gt;insert_one( $doc )
    }
    catch {
        if ( $_-&gt;$_isa(&quot;MongoDB::DuplicateKeyError&quot; ) {
            ...
        }
        else {
            ...
        }
    };
</pre>
<p>To retry failures automatically, consider using Try::Tiny::Retry.</p> <h3>Transactions</h3>
<p>To conduct operations in a transactions, get a MongoDB::ClientSession from &quot;start_session&quot; in MongoDB::MongoClient. Start the transaction on the session using &quot;start_transaction&quot; and pass the session as an option to all operations. Then call &quot;commit_transaction&quot; or &quot;abort_transaction&quot; on the session. See the MongoDB::ClientSession for options and usage details.</p>
<p>For detailed instructions on using transactions with MongoDB, see the MongoDB manual page: Transactions &lt;https://docs.mongodb.com/master/core/transactions&gt;.</p> <h3>Terminology</h3>
<p><i>Document</i></p>
<p>A collection of key-value pairs. A Perl hash is a document. Array references with an even number of elements and Tie::IxHash objects may also be used as documents.</p>
<p><i>Ordered document</i></p>
<p>Many MongoDB::Collection method parameters or options require an <b>ordered</b> <b>document</b>: an ordered list of key/value pairs. Perl's hashes are <b>not</b> ordered and since Perl v5.18 are guaranteed to have random order. Therefore, when an ordered document is called for, you may use an array reference of pairs or a Tie::IxHash object. You may use a hash reference if there is only one key/value pair.</p>
<p><i>Filter expression</i></p>
<p>A filter expression provides the query criteria &lt;http://docs.mongodb.org/manual/tutorial/query-documents/&gt; to select a document for deletion. It must be an &quot;Ordered document&quot;.</p> <h2>ATTRIBUTES</h2> <h3>database</h3>
<p>The MongoDB::Database representing the database that contains the collection.</p> <h3>name</h3>
<p>The name of the collection.</p> <h3>read_preference</h3>
<p>A MongoDB::ReadPreference object. It may be initialized with a string corresponding to one of the valid read preference modes or a hash reference that will be coerced into a new MongoDB::ReadPreference object. By default it will be inherited from a MongoDB::Database object.</p> <h3>write_concern</h3>
<p>A MongoDB::WriteConcern object. It may be initialized with a hash reference that will be coerced into a new MongoDB::WriteConcern object. By default it will be inherited from a MongoDB::Database object.</p> <h3>read_concern</h3>
<p>A MongoDB::ReadConcern object. May be initialized with a hash reference or a string that will be coerced into the level of read concern.</p>
<p>By default it will be inherited from a MongoDB::Database object.</p> <h3>max_time_ms</h3>
<p>Specifies the default maximum amount of time in milliseconds that the server should use for working on a query.</p>
<p><b>Note</b>: this will only be used for server versions 2.6 or greater, as that was when the $maxTimeMS meta-operator was introduced.</p> <h3>bson_codec</h3>
<p>An object that provides the &quot;encode_one&quot; and &quot;decode_one&quot; methods, such as from BSON. It may be initialized with a hash reference that will be coerced into a new BSON object. By default it will be inherited from a MongoDB::Database object.</p> <h2>METHODS</h2> <h3>client</h3>
<pre>    $client = $coll-&gt;client;
</pre>
<p>Returns the MongoDB::MongoClient object associated with this object.</p> <h3>full_name</h3>
<pre>    $full_name = $coll-&gt;full_name;
</pre>
<p>Returns the full name of the collection, including the namespace of the database it's in prefixed with a dot character. E.g. collection &quot;foo&quot; in database &quot;test&quot; would result in a &quot;full_name&quot; of &quot;test.foo&quot;.</p> <h3>indexes</h3>
<pre>    $indexes = $collection-&gt;indexes;
    $collection-&gt;indexes-&gt;create_one( [ x =&gt; 1 ], { unique =&gt; 1 } );
    $collection-&gt;indexes-&gt;drop_all;
</pre>
<p>Returns a MongoDB::IndexView object for managing the indexes associated with the collection.</p> <h3>clone</h3>
<pre>    $coll2 = $coll1-&gt;clone( write_concern =&gt; { w =&gt; 2 } );
</pre>
<p>Constructs a copy of the original collection, but allows changing attributes in the copy.</p> <h3>with_codec</h3>
<pre>    $coll2 = $coll1-&gt;with_codec( $new_codec );
    $coll2 = $coll1-&gt;with_codec( prefer_numeric =&gt; 1 );
</pre>
<p>Constructs a copy of the original collection, but clones the &quot;bson_codec&quot;. If given an object that does &quot;encode_one&quot; and &quot;decode_one&quot;, it is equivalent to:</p>

<pre>    $coll2 = $coll1-&gt;clone( bson_codec =&gt; $new_codec );
</pre>
<p>If given a hash reference or a list of key/value pairs, it is equivalent to:</p>

<pre>    $coll2 = $coll1-&gt;clone(
        bson_codec =&gt; $coll1-&gt;bson_codec-&gt;clone( @list )
    );
</pre> <h3>insert_one</h3>
<pre>    $res = $coll-&gt;insert_one( $document );
    $res = $coll-&gt;insert_one( $document, $options );
    $id = $res-&gt;inserted_id;
</pre>
<p>Inserts a single document into the database and returns a MongoDB::InsertOneResult or MongoDB::UnacknowledgedResult object.</p>
<p>If no &quot;_id&quot; field is present, one will be added when a document is serialized for the database without modifying the original document. The generated &quot;_id&quot; may be retrieved from the result object.</p>
<p>An optional hash reference of options may be given.</p>
<p>Valid options include:</p>
<ul> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul> <h3>insert_many</h3>
<pre>    $res = $coll-&gt;insert_many( [ @documents ] );
    $res = $coll-&gt;insert_many( [ @documents ], { ordered =&gt; 0 } );
</pre>
<p>Inserts each of the documents in an array reference into the database and returns a MongoDB::InsertManyResult or MongoDB::UnacknowledgedResult. This is syntactic sugar for doing a MongoDB::BulkWrite operation.</p>
<p>If no &quot;_id&quot; field is present, one will be added when a document is serialized for the database without modifying the original document. The generated &quot;_id&quot; may be retrieved from the result object.</p>
<p>An optional hash reference of options may be provided.</p>
<p>Valid options include:</p>
<ul> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;ordered&quot; – when true, the server will halt insertions after the first error (if any). When false, all documents will be processed and any error will only be thrown after all insertions are attempted. The default is true.</li>
</ul>
<p>On MongoDB servers before version 2.6, &quot;insert_many&quot; bulk operations are emulated with individual inserts to capture error information. On 2.6 or later, this method will be significantly faster than individual &quot;insert_one&quot; calls.</p> <h3>delete_one</h3>
<pre>    $res = $coll-&gt;delete_one( $filter );
    $res = $coll-&gt;delete_one( { _id =&gt; $id } );
    $res = $coll-&gt;delete_one( $filter, { collation =&gt; { locale =&gt; &quot;en_US&quot; } } );
</pre>
<p>Deletes a single document that matches a filter expression and returns a MongoDB::DeleteResult or MongoDB::UnacknowledgedResult object.</p>
<p>A hash reference of options may be provided.</p>
<p>Valid options include:</p>
<ul> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul> <h3>delete_many</h3>
<pre>    $res = $coll-&gt;delete_many( $filter );
    $res = $coll-&gt;delete_many( { name =&gt; &quot;Larry&quot; } );
    $res = $coll-&gt;delete_many( $filter, { collation =&gt; { locale =&gt; &quot;en_US&quot; } } );
</pre>
<p>Deletes all documents that match a filter expression and returns a MongoDB::DeleteResult or MongoDB::UnacknowledgedResult object.</p>
<p>Valid options include:</p>
<ul> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul> <h3>replace_one</h3>
<pre>    $res = $coll-&gt;replace_one( $filter, $replacement );
    $res = $coll-&gt;replace_one( $filter, $replacement, { upsert =&gt; 1 } );
</pre>
<p>Replaces one document that matches a filter expression and returns a MongoDB::UpdateResult or MongoDB::UnacknowledgedResult object.</p>
<p>The replacement document must not have any field-update operators in it (e.g. $set).</p>
<p>A hash reference of options may be provided.</p>
<p>Valid options include:</p>
<ul> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</li> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;upsert&quot; – defaults to false; if true, a new document will be added if one is not found</li>
</ul> <h3>update_one</h3>
<pre>    $res = $coll-&gt;update_one( $filter, $update );
    $res = $coll-&gt;update_one( $filter, $update, { upsert =&gt; 1 } );
</pre>
<p>Updates one document that matches a filter expression and returns a MongoDB::UpdateResult or MongoDB::UnacknowledgedResult object.</p>
<p>The update document must have only field-update operators in it (e.g. $set).</p>
<p>A hash reference of options may be provided.</p>
<p>Valid options include:</p>
<ul> <li>&quot;arrayFilters&quot; - An array of filter documents that determines which array elements to modify for an update operation on an array field. Only available for MongoDB servers of version 3.6+.</li> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</li> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;upsert&quot; – defaults to false; if true, a new document will be added if one is not found by taking the filter expression and applying the update document operations to it prior to insertion.</li>
</ul> <h3>update_many</h3>
<pre>    $res = $coll-&gt;update_many( $filter, $update );
    $res = $coll-&gt;update_many( $filter, $update, { upsert =&gt; 1 } );
</pre>
<p>Updates one or more documents that match a filter expression and returns a MongoDB::UpdateResult or MongoDB::UnacknowledgedResult object.</p>
<p>The update document must have only field-update operators in it (e.g. $set).</p>
<p>A hash reference of options may be provided.</p>
<p>Valid options include:</p>
<ul> <li>&quot;arrayFilters&quot; - An array of filter documents that determines which array elements to modify for an update operation on an array field. Only available for MongoDB servers of version 3.6+.</li> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</li> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;upsert&quot; – defaults to false; if true, a new document will be added if one is not found by taking the filter expression and applying the update document operations to it prior to insertion.</li>
</ul> <h3>find</h3>
<pre>    $cursor = $coll-&gt;find( $filter );
    $cursor = $coll-&gt;find( $filter, $options );
    $cursor = $coll-&gt;find({ i =&gt; { '$gt' =&gt; 42 } }, {limit =&gt; 20});
</pre>
<p>Executes a query with a filter expression and returns a <b>lazy</b> &quot;MongoDB::Cursor&quot; object. (The query is not immediately issued to the server; see below for details.)</p>
<p>The query can be customized using MongoDB::Cursor methods, or with an optional hash reference of options.</p>
<p>Valid options include:</p>
<ul> <li>&quot;allowPartialResults&quot; - get partial results from a mongos if some shards are down (instead of throwing an error).</li> <li>&quot;batchSize&quot; – the number of documents to return per batch.</li> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;comment&quot; – attaches a comment to the query.</li> <li>&quot;cursorType&quot; – indicates the type of cursor to use. It must be one of three string values: 'non_tailable' (the default), 'tailable', and 'tailable_await'.</li> <li>&quot;hint&quot; – specify an index to use &lt;http://docs.mongodb.org/manual/reference/command/count/#specify-the-index-to-use&gt;; must be a string, array reference, hash reference or Tie::IxHash object.</li> <li>&quot;limit&quot; – the maximum number of documents to return.</li> <li>&quot;max&quot; – specify the <b>exclusive</b> upper bound for a specific index.</li> <li>&quot;maxAwaitTimeMS&quot; – the maximum amount of time for the server to wait on new documents to satisfy a tailable cursor query. This only applies to a &quot;cursorType&quot; of 'tailable_await'; the option is otherwise ignored. (Note, this will be ignored for servers before version 3.2.)</li> <li>&quot;maxScan&quot; – (DEPRECATED) maximum number of documents or index keys to scan.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time to allow the query to run. (Note, this will be ignored for servers before version 2.6.)</li> <li>&quot;min&quot; – specify the <b>inclusive</b> lower bound for a specific index.</li> <li>&quot;modifiers&quot; – (DEPRECATED) a hash reference of dollar-prefixed query modifiers &lt;http://docs.mongodb.org/manual/reference/operator/query-modifier/&gt; modifying the output or behavior of a query. Top-level options will always take precedence over corresponding modifiers. Supported modifiers include $comment, $hint, $maxScan, $maxTimeMS, $max, $min, $orderby, $returnKey, $showDiskLoc, and $snapshot. Some options may not be supported by newer server versions.</li> <li>&quot;noCursorTimeout&quot; – if true, prevents the server from timing out a cursor after a period of inactivity.</li> <li>&quot;projection&quot; - a hash reference defining fields to return. See &quot;limit fields to return &lt;http://docs.mongodb.org/manual/tutorial/project-fields-from-query-results/&gt;&quot; in the MongoDB documentation for details.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;returnKey&quot; – Only return the index field or fields for the results of the query &lt;https://docs.mongodb.com/manual/reference/operator/meta/returnKey/&gt;.</li> <li>&quot;showRecordId&quot; – modifies the output of a query by adding a field $recordId &lt;https://docs.mongodb.com/manual/reference/method/cursor.showRecordId/&gt; that uniquely identifies a document in a collection.</li> <li>&quot;skip&quot; – the number of documents to skip before returning.</li> <li>&quot;sort&quot; – an ordered document defining the order in which to return matching documents. See the $orderby documentation &lt;https://docs.mongodb.com/manual/reference/operator/meta/orderby/&gt; for examples.</li>
</ul>
<p>For more information, see the Read Operations Overview &lt;http://docs.mongodb.org/manual/core/read-operations-introduction/&gt; in the MongoDB documentation.</p>
<p><b>Note</b>, a MongoDB::Cursor object holds the query and does not issue the query to the server until the result method is called on it or until an iterator method like next is called. Performance will be better directly on a MongoDB::QueryResult object:</p>

<pre>    my $query_result = $coll-&gt;find( $filter )-&gt;result;
    while ( my $next = $query_result-&gt;next ) {
        ...
    }
</pre> <h3>find_one</h3>
<pre>    $doc = $collection-&gt;find_one( $filter, $projection );
    $doc = $collection-&gt;find_one( $filter, $projection, $options );
</pre>
<p>Executes a query with a filter expression and returns a single document.</p>
<p>If a projection argument is provided, it must be a hash reference specifying fields to return. See Limit fields to return &lt;http://docs.mongodb.org/manual/tutorial/project-fields-from-query-results/&gt; in the MongoDB documentation for details.</p>
<p>If only a filter is provided or if the projection document is an empty hash reference, all fields will be returned.</p>

<pre>    my $doc = $collection-&gt;find_one( $filter );
    my $doc = $collection-&gt;find_one( $filter, {}, $options );
</pre>
<p>A hash reference of options may be provided as a third argument. Valid keys include:</p>
<ul> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run. (Note, this will be ignored for servers before version 2.6.)</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;sort&quot; – an ordered document defining the order in which to return matching documents. If $orderby also exists in the modifiers document, the sort field overwrites $orderby. See docs for $orderby &lt;http://docs.mongodb.org/manual/reference/operator/meta/orderby/&gt;.</li>
</ul>
<p>See also core documentation on querying: &lt;http://docs.mongodb.org/manual/core/read/&gt;.</p> <h3>find_id</h3>
<pre>    $doc = $collection-&gt;find_id( $id );
    $doc = $collection-&gt;find_id( $id, $projection );
    $doc = $collection-&gt;find_id( $id, $projection, $options );
</pre>
<p>Executes a query with a filter expression of &quot;{ _id =&gt; $id }&quot; and returns a single document.</p>
<p>See the find_one documentation for details on the $projection and $options parameters.</p>
<p>See also core documentation on querying: &lt;http://docs.mongodb.org/manual/core/read/&gt;.</p> <h3>find_one_and_delete</h3>
<pre>    $doc = $coll-&gt;find_one_and_delete( $filter );
    $doc = $coll-&gt;find_one_and_delete( $filter, $options );
</pre>
<p>Given a filter expression, this deletes a document from the database and returns it as it appeared before it was deleted.</p>
<p>A hash reference of options may be provided. Valid keys include:</p>
<ul> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run. (Note, this will be ignored for servers before version 2.6.)</li> <li>&quot;projection&quot; - a hash reference defining fields to return. See &quot;limit fields to return &lt;http://docs.mongodb.org/manual/tutorial/project-fields-from-query-results/&gt;&quot; in the MongoDB documentation for details.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;sort&quot; – an ordered document defining the order in which to return matching documents. See docs for $orderby &lt;http://docs.mongodb.org/manual/reference/operator/meta/orderby/&gt;.</li>
</ul> <h3>find_one_and_replace</h3>
<pre>    $doc = $coll-&gt;find_one_and_replace( $filter, $replacement );
    $doc = $coll-&gt;find_one_and_replace( $filter, $replacement, $options );
</pre>
<p>Given a filter expression and a replacement document, this replaces a document from the database and returns it as it was either right before or right after the replacement. The default is 'before'.</p>
<p>The replacement document must not have any field-update operators in it (e.g. $set).</p>
<p>A hash reference of options may be provided. Valid keys include:</p>
<ul> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</li> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run.</li> <li>&quot;projection&quot; - a hash reference defining fields to return. See &quot;limit fields to return &lt;http://docs.mongodb.org/manual/tutorial/project-fields-from-query-results/&gt;&quot; in the MongoDB documentation for details.</li> <li>&quot;returnDocument&quot; – either the string 'before' or 'after', to indicate whether the returned document should be the one before or after replacement. The default is 'before'.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;sort&quot; – an ordered document defining the order in which to return matching documents. See docs for $orderby &lt;http://docs.mongodb.org/manual/reference/operator/meta/orderby/&gt;.</li> <li>&quot;upsert&quot; – defaults to false; if true, a new document will be added if one is not found</li>
</ul> <h3>find_one_and_update</h3>
<pre>    $doc = $coll-&gt;find_one_and_update( $filter, $update );
    $doc = $coll-&gt;find_one_and_update( $filter, $update, $options );
</pre>
<p>Given a filter expression and a document of update operators, this updates a single document and returns it as it was either right before or right after the update. The default is 'before'.</p>
<p>The update document must contain only field-update operators (e.g. $set).</p>
<p>A hash reference of options may be provided. Valid keys include:</p>
<ul> <li>&quot;arrayFilters&quot; - An array of filter documents that determines which array elements to modify for an update operation on an array field. Only available for MongoDB servers of version 3.6+.</li> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</li> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run. (Note, this will be ignored for servers before version 2.6.)</li> <li>&quot;projection&quot; - a hash reference defining fields to return. See &quot;limit fields to return &lt;http://docs.mongodb.org/manual/tutorial/project-fields-from-query-results/&gt;&quot; in the MongoDB documentation for details.</li> <li>&quot;returnDocument&quot; – either the string 'before' or 'after', to indicate whether the returned document should be the one before or after replacement. The default is 'before'.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li> <li>&quot;sort&quot; – an ordered document defining the order in which to return matching documents. See docs for $orderby &lt;http://docs.mongodb.org/manual/reference/operator/meta/orderby/&gt;.</li> <li>&quot;upsert&quot; – defaults to false; if true, a new document will be added if one is not found</li>
</ul> <h3>watch</h3>
<p>Watches for changes on this collection-</p>
<p>Perform an aggregation with an implicit initial $changeStream stage and returns a MongoDB::ChangeStream result which can be used to iterate over the changes in the collection. This functionality is available since MongoDB 3.6.</p>

<pre>    my $stream = $collection-&gt;watch();
    my $stream = $collection-&gt;watch( \@pipeline );
    my $stream = $collection-&gt;watch( \@pipeline, \%options );
    while (1) {
        # This inner loop will only run until no more changes are
        # available.
        while (my $change = $stream-&gt;next) {
            # process $change
        }
    }
</pre>
<p>The returned stream will not block forever waiting for changes. If you want to respond to changes over a longer time use &quot;maxAwaitTimeMS&quot; and regularly call &quot;next&quot; in a loop.</p>
<p><b>Note</b>: Using this helper method is preferred to manually aggregating with a $changeStream stage, since it will automatically resume when the connection was terminated.</p>
<p>The optional first argument must be an array-ref of aggregation pipeline &lt;http://docs.mongodb.org/manual/core/aggregation-pipeline/&gt; documents. Each pipeline document must be a hash reference. Not all pipeline stages are supported after $changeStream.</p>
<p>The optional second argument is a hash reference with options:</p>
<ul> <li>&quot;fullDocument&quot; - The fullDocument to pass as an option to the $changeStream stage. Allowed values: &quot;default&quot;, &quot;updateLookup&quot;. Defaults to &quot;default&quot;. When set to &quot;updateLookup&quot;, the change notification for partial updates will include both a delta describing the changes to the document, as well as a copy of the entire document that was changed from some time after the change occurred.</li> <li>&quot;resumeAfter&quot; - The logical starting point for this change stream. This value can be obtained from the &quot;_id&quot; field of a document returned by &quot;next&quot; in MongoDB::ChangeStream. Cannot be specified together with &quot;startAtOperationTime&quot;</li> <li>&quot;maxAwaitTimeMS&quot; - The maximum number of milliseconds for the server to wait before responding.</li> <li>&quot;startAtOperationTime&quot; - A BSON::Timestamp specifying at what point in time changes will start being watched. Cannot be specified together with &quot;resumeAfter&quot;. Plain values will be coerced to BSON::Timestamp objects.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul>
<p>See &quot;aggregate&quot; for more available options.</p>
<p>See the manual section on Change Streams &lt;https://docs.mongodb.com/manual/changeStreams/&gt; for general usage information on change streams.</p>
<p>See the Change Streams specification &lt;https://github.com/mongodb/specifications/blob/master/source/change-streams.rst&gt; for details on change streams.</p> <h3>aggregate</h3>
<pre>    @pipeline = (
        { '$group' =&gt; { _id =&gt; '$state,' totalPop =&gt; { '$sum' =&gt; '$pop' } } },
        { '$match' =&gt; { totalPop =&gt; { '$gte' =&gt; 10 * 1000 * 1000 } } }
    );
    $result = $collection-&gt;aggregate( \@pipeline );
    $result = $collection-&gt;aggregate( \@pipeline, $options );
</pre>
<p>Runs a query using the MongoDB 2.2+ aggregation framework and returns a MongoDB::QueryResult object.</p>
<p>The first argument must be an array-ref of aggregation pipeline &lt;http://docs.mongodb.org/manual/core/aggregation-pipeline/&gt; documents. Each pipeline document must be a hash reference.</p>
<p><b>Note</b>: Some pipeline documents have ordered arguments, such as $sort. Be sure to provide these argument using Tie::IxHash. E.g.:</p>

<pre>    { '$sort' =&gt; Tie::IxHash-&gt;new( age =&gt; -1, posts =&gt; 1 ) }
</pre>
<p>A hash reference of options may be provided. Valid keys include:</p>
<ul> <li>&quot;allowDiskUse&quot; – if, true enables writing to temporary files.</li> <li>&quot;batchSize&quot; – the number of documents to return per batch.</li> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled. (Note, this will be ignored for servers before version 3.2.)</li> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;explain&quot; – if true, return a single document with execution information.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run. (Note, this will be ignored for servers before version 2.6.)</li> <li>&quot;hint&quot; - An index to use for this aggregation. (Only compatible with servers above version 3.6.) For more information, see the other aggregate options here: &lt;https://docs.mongodb.com/manual/reference/command/aggregate/index.html&gt;</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul>
<p><b>Note</b> MongoDB 2.6+ added the '$out' pipeline operator. If this operator is used to write aggregation results directly to a collection, an empty result will be returned. Create a new collection&gt; object to query the generated result collection. When $out is used, the command is treated as a write operation and read preference is ignored.</p>
<p>See Aggregation &lt;http://docs.mongodb.org/manual/aggregation/&gt; in the MongoDB manual for more information on how to construct aggregation queries.</p>
<p><b>Note</b> The use of aggregation cursors is automatic based on your server version. However, if migrating a sharded cluster from MongoDB 2.4 to 2.6 or later, you must upgrade your mongod servers first before your mongos routers or aggregation queries will fail. As a workaround, you may pass &quot;cursor =&gt; undef&quot; as an option.</p> <h3>count_documents</h3>
<pre>    $count = $coll-&gt;count_documents( $filter );
    $count = $coll-&gt;count_documents( $filter, $options );
</pre>
<p>Returns a count of documents matching a filter expression. To return a count of all documents, use an empty hash reference as the filter.</p>
<p><b>NOTE</b>: this may result in a scan of all documents in the collection. For a fast count of the total documents in a collection see &quot;estimated_document_count&quot; instead.</p>
<p>A hash reference of options may be provided. Valid keys include:</p>
<ul> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;hint&quot; – specify an index to use; must be a string, array reference, hash reference or Tie::IxHash object. (Requires server version 3.6 or later.)</li> <li>&quot;limit&quot; – the maximum number of documents to count.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run. (Note, this will be ignored for servers before version 2.6.)</li> <li>&quot;skip&quot; – the number of documents to skip before counting documents.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul>
<p><b>NOTE</b>: When upgrading from the deprecated &quot;count&quot; method, some legacy operators are not supported and must be replaced:</p>

<pre>    +-------------+--------------------------------+
    | Legacy      | Modern Replacement             |
    +=============+================================+
    | $where      | $expr (Requires MongoDB 3.6+)  |
    +-------------+--------------------------------+
    | $near       | $geoWithin with $center        |
    +-------------+--------------------------------+
    | $nearSphere | $geoWithin with $centerSphere  |
    +-------------+--------------------------------+
</pre> <h3>estimated_document_count</h3>
<pre>    $count = $coll-&gt;estimated_document_count();
    $count = $coll-&gt;estimated_document_count($options);
</pre>
<p>Returns an estimated count of documents based on collection metadata.</p>
<p><b>NOTE</b>: this method does not support sessions or transactions.</p>
<p>A hash reference of options may be provided. Valid keys include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run. (Note, this will be ignored for servers before version 2.6.)</dd>
</dl> <h3>distinct</h3>
<pre>    $result = $coll-&gt;distinct( $fieldname );
    $result = $coll-&gt;distinct( $fieldname, $filter );
    $result = $coll-&gt;distinct( $fieldname, $filter, $options );
</pre>
<p>Returns a MongoDB::QueryResult object that will provide distinct values for a specified field name.</p>
<p>The query may be limited by an optional filter expression.</p>
<p>A hash reference of options may be provided. Valid keys include:</p>
<ul> <li>&quot;collation&quot; - a document defining the collation for this operation. See docs for the format of the collation document here: &lt;https://docs.mongodb.com/master/reference/collation/&gt;.</li> <li>&quot;maxTimeMS&quot; – the maximum amount of time in milliseconds to allow the command to run. (Note, this will be ignored for servers before version 2.6.)</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul>
<p>See documentation for the distinct command &lt;http://docs.mongodb.org/manual/reference/command/distinct/&gt; for details.</p> <h3>rename</h3>
<pre>    $newcollection = $collection-&gt;rename(&quot;mynewcollection&quot;);
</pre>
<p>Renames the collection. If a collection already exists with the new collection name, this method will throw an exception.</p>
<p>A hashref of options may be provided.</p>
<p>Valid options include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</dd>
</dl>
<p>It returns a new MongoDB::Collection object corresponding to the renamed collection.</p> <h3>drop</h3>
<pre>    $collection-&gt;drop;
</pre>
<p>Deletes a collection as well as all of its indexes.</p> <h3>ordered_bulk</h3>
<pre>    $bulk = $coll-&gt;ordered_bulk;
    $bulk-&gt;insert_one( $doc1 );
    $bulk-&gt;insert_one( $doc2 );
    ...
    $result = $bulk-&gt;execute;
</pre>
<p>Returns a MongoDB::BulkWrite object to group write operations into fewer network round-trips. This method creates an <b>ordered</b> operation, where operations halt after the first error. See MongoDB::BulkWrite for more details.</p>
<p>The method &quot;initialize_ordered_bulk_op&quot; may be used as an alias.</p>
<p>A hash reference of options may be provided.</p>
<p>Valid options include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</dd>
</dl> <h3>unordered_bulk</h3>
<p>This method works just like &quot;ordered_bulk&quot; except that the order that operations are sent to the database is not guaranteed and errors do not halt processing. See MongoDB::BulkWrite for more details.</p>
<p>The method &quot;initialize_unordered_bulk_op&quot; may be used as an alias.</p>
<p>A hash reference of options may be provided.</p>
<p>Valid options include:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</dd>
</dl> <h3>bulk_write</h3>
<pre>    $res = $coll-&gt;bulk_write( [ @requests ], $options )
</pre>
<p>This method provides syntactic sugar to construct and execute a bulk operation directly, without using &quot;initialize_ordered_bulk&quot; or &quot;initialize_unordered_bulk&quot; to generate a MongoDB::BulkWrite object and then calling methods on it. It returns a MongoDB::BulkWriteResponse object just like the MongoDB::BulkWrite execute method.</p>
<p>The first argument must be an array reference of requests. Requests consist of pairs of a MongoDB::Collection write method name (e.g. &quot;insert_one&quot;, &quot;delete_many&quot;) and an array reference of arguments to the corresponding method name. They may be given as pairs, or as hash or array references:</p>

<pre>    # pairs -- most efficient
    @requests = (
        insert_one  =&gt; [ { x =&gt; 1 } ],
        replace_one =&gt; [ { x =&gt; 1 }, { x =&gt; 4 } ],
        delete_one  =&gt; [ { x =&gt; 4 } ],
        update_many =&gt; [ { x =&gt; { '$gt' =&gt; 5 } }, { '$inc' =&gt; { x =&gt; 1 } } ],
    );
    # hash references
    @requests = (
        { insert_one  =&gt; [ { x =&gt; 1 } ] },
        { replace_one =&gt; [ { x =&gt; 1 }, { x =&gt; 4 } ] },
        { delete_one  =&gt; [ { x =&gt; 4 } ] },
        { update_many =&gt; [ { x =&gt; { '$gt' =&gt; 5 } }, { '$inc' =&gt; { x =&gt; 1 } } ] },
    );
    # array references
    @requests = (
        [ insert_one  =&gt; [ { x =&gt; 1 } ] ],
        [ replace_one =&gt; [ { x =&gt; 1 }, { x =&gt; 4 } ] ],
        [ delete_one  =&gt; [ { x =&gt; 4 } ] ],
        [ update_many =&gt; [ { x =&gt; { '$gt' =&gt; 5 } }, { '$inc' =&gt; { x =&gt; 1 } } ] ],
    );
</pre>
<p>Valid method names include &quot;insert_one&quot;, &quot;insert_many&quot;, &quot;delete_one&quot;, &quot;delete_many&quot; &quot;replace_one&quot;, &quot;update_one&quot;, &quot;update_many&quot;.</p>
<p>An optional hash reference of options may be provided.</p>
<p>Valid options include:</p>
<ul> <li>&quot;bypassDocumentValidation&quot; - skips document validation, if enabled; this is ignored for MongoDB servers older than version 3.2.</li> <li>&quot;ordered&quot; – when true, the bulk operation is executed like &quot;initialize_ordered_bulk&quot;. When false, the bulk operation is executed like &quot;initialize_unordered_bulk&quot;. The default is true.</li> <li>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</li>
</ul>
<p>See MongoDB::BulkWrite for more details on bulk writes. Be advised that the legacy Bulk API method names differ slightly from MongoDB::Collection method names.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
