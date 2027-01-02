---
title: "MongoDB::BulkWrite(3)"
name: "mongodb-bulkwrite"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongodb-bulkwrite/"
description: "MongoDB::BulkWrite – MongoDB bulk write interface"
---

<p>MongoDB::BulkWrite – MongoDB bulk write interface</p> <h2>VERSION</h2>
<p>version v2.2.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use Safe::Isa;
    use Try::Tiny;
    my $bulk = $collection-&gt;initialize_ordered_bulk_op;
    $bulk-&gt;insert_one( $doc );
    $bulk-&gt;find( $query )-&gt;upsert-&gt;replace_one( $doc )
    $bulk-&gt;find( $query )-&gt;update( $modification )
    my $result = try {
        $bulk-&gt;execute;
    }
    catch {
        if ( $_-&gt;$isa("MongoDB::WriteConcernError") ) {
            warn "Write concern failed";
        }
        else {
            die $_;
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>This class constructs a list of write operations to perform in bulk for a single collection. On a MongoDB 2.6 or later server with write command support this allow grouping similar operations together for transit to the database, minimizing network round-trips.</p>
<p>To begin a bulk operation, use one these methods from MongoDB::Collection:</p>
<ul> <li>initialize_ordered_bulk_op</li> <li>initialize_unordered_bulk_op</li>
</ul> <h3>Ordered Operations</h3>
<p>With an ordered operations list, MongoDB executes the write operations in the list serially. If an error occurs during the processing of one of the write operations, MongoDB will return without processing any remaining write operations in the list.</p> <h3>Unordered Operations</h3>
<p>With an unordered operations list, MongoDB can execute in parallel, as well as in a nondeterministic order, the write operations in the list. If an error occurs during the processing of one of the write operations, MongoDB will continue to process remaining write operations in the list.</p> <h2>ATTRIBUTES</h2> <h3>collection (required)</h3>
<p>The MongoDB::Collection where the operations are to be performed.</p> <h3>ordered (required)</h3>
<p>A boolean for whether or not operations should be ordered (true) or unordered (false).</p> <h3>bypassDocumentValidation</h3>
<p>A boolean for whether or not operations should bypass document validation. Default is false.</p> <h2>METHODS</h2> <h3>find</h3>
<pre>    $view = $bulk-&gt;find( $query_document );
</pre>
<p>The &quot;find&quot; method returns a MongoDB::BulkWriteView object that allows write operations like &quot;update&quot; or &quot;remove&quot;, constrained by a query document.</p>
<p>A query document is required. Use an empty hashref for no criteria:</p>

<pre>    $bulk-&gt;find( {} )-&gt;remove; # remove all documents!
</pre>
<p>An exception will be thrown on error.</p> <h3>insert_one</h3>
<pre>    $bulk-&gt;insert_one( $doc );
</pre>
<p>Queues a document for insertion when &quot;execute&quot; is called. The document may be a hash reference, an array reference (with balanced key/value pairs) or a Tie::IxHash object. If the document does not have an &quot;_id&quot; field, one will be added to the original.</p>
<p>The method has an empty return on success; an exception will be thrown on error.</p> <h3>execute</h3>
<pre>    my $result = $bulk-&gt;execute;
    # Optional write concern:
    my $result = $bulk-&gt;execute( $concern );
    # With options
    my $result = $bulk-&gt;execute( $concern, $options );
</pre>
<p>Executes the queued operations. The order and semantics depend on whether the bulk object is ordered or unordered:</p>
<ul> <li>ordered — operations are executed in order, but operations of the same type (e.g. multiple inserts) may be grouped together and sent to the server. If the server returns an error, the bulk operation will stop and an error will be thrown.</li> <li>unordered — operations are grouped by type and sent to the server in an unpredictable order. After all operations are sent, if any errors occurred, an error will be thrown.</li>
</ul>
<p>When grouping operations of a type, operations will be sent to the server in batches not exceeding 16MiB or 1000 items (for a version 2.6 or later server) or individually (for legacy servers without write command support).</p>
<p>A write concern is optional, and can either take a pre-constructed WriteConcern object, or the arguments to construct one. For information on write concerns, see MongoDB::WriteConcern.</p>
<p>The options argument is an optional hashref which can contain the following values:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;session&quot; - the session to use for these operations. If not supplied, will use an implicit session. For more information see MongoDB::ClientSession</dd>
</dl>
<p>This method returns a MongoDB::BulkWriteResult object if the bulk operation executes successfully.</p>
<p>Typical errors might include:</p>
<ul> <li>&quot;MongoDB::WriteError&quot; — one or more write operations failed</li> <li>&quot;MongoDB::WriteConcernError&quot; - all writes were accepted by a primary, but the write concern failed</li> <li>&quot;MongoDB::DatabaseError&quot; — a command to the database failed entirely</li>
</ul>
<p>See MongoDB::Error for more on error handling.</p>
<p><b>NOTE</b>: it is an error to call &quot;execute&quot; without any operations or to call &quot;execute&quot; more than once on the same bulk object.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Rassi &lt;rassi@mongodb.com&gt;</li> <li>Mike Friedman &lt;friedo@friedo.com&gt;</li> <li>Kristina Chodorow &lt;k.chodorow@gmail.com&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
